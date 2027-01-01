// Index both widths in one pass. Python sends one document per line,
// then imports the sorted posting lists into a single SQLite database.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>

namespace {
struct Posting {
  uint32_t last = 0;
  std::string ids;

  void add(uint32_t id) {
    if (last == id)
      return;
    // Store gaps between increasing document IDs as unsigned LEB128.
    uint32_t gap = id - last;
    last = id;
    while (gap >= 128) {
      ids.push_back(static_cast<char>((gap & 127) | 128));
      gap >>= 7;
    }
    ids.push_back(static_cast<char>(gap));
  }
};

using Index = std::unordered_map<uint32_t, Posting>;

// Each letter takes five bits (A=1 through Z=26). The low N bits hold
// the lowercase flags, so a single range lookup finds every spelling.
// The first letter is nonzero, so four and five letters have disjoint keys.
template <unsigned N>
void record(Index &index, uint32_t id, uint32_t letters, uint32_t lower) {
  constexpr uint32_t letter_mask = (1u << (5 * N)) - 1;
  constexpr uint32_t case_mask = (1u << N) - 1;
  const uint32_t key = ((letters & letter_mask) << N) | (lower & case_mask);
  index[key].add(id);
}

void scan(Index &index, uint32_t id, const std::string &body) {
  uint32_t letters = 0, lower = 0;
  size_t run = 0;
  for (unsigned char c : body) {
    if ((c | 32) < 'a' || (c | 32) > 'z') {
      run = 0;
      continue;
    }
    letters = (letters << 5) | (c & 31);
    lower = (lower << 1) | ((c >> 5) & 1);
    ++run;
    if (run >= 4)
      record<4>(index, id, letters, lower);
    if (run >= 5)
      record<5>(index, id, letters, lower);
  }
}
} // namespace

int main() {
  std::ios::sync_with_stdio(false);
  std::cin.tie(nullptr);
  Index index;
  std::string body;
  uint32_t id = 0, last = 0;
  while (std::cin >> id) {
    if (id <= last || !std::getline(std::cin, body))
      return 1;
    scan(index, id, body);
    last = id;
  }
  if (!std::cin.eof() || std::cin.bad())
    return 1;

  std::vector<uint32_t> keys;
  keys.reserve(index.size());
  for (const auto &entry : index)
    keys.push_back(entry.first);
  std::sort(keys.begin(), keys.end());
  for (auto key : keys) {
    const auto &data = index.at(key).ids;
    const uint32_t header[] = {key, static_cast<uint32_t>(data.size())};
    std::cout.write(reinterpret_cast<const char *>(header), sizeof(header));
    std::cout.write(data.data(), data.size());
  }
  return std::cout.flush() ? 0 : 1;
}
