import { readFileSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { close, createIndex } from "pagefind";

function checkErrors({ errors }, action) {
  if (errors.length) {
    throw new Error(`${action}: ${errors.join("\n")}`);
  }
}

const [siteRoot, outputPath] = process.argv.slice(-2);
if (process.argv.length < 3 || !siteRoot || !outputPath) {
  throw new Error("Pass the site root and the search output directory.");
}

// Read piped input as bytes to avoid Node's UTF-8 pipe bug (nodejs/node#66341).
const sources = JSON.parse(readFileSync(0).toString("utf8"));
if (!Array.isArray(sources)) {
  throw new Error("Pass an array of HTML paths or title records on standard input.");
}

function filterMetadata(filters) {
  return Object.entries(filters).flatMap(([name, values]) =>
    values.map((value) => {
      const escaped = value.replaceAll("&", "&amp;").replaceAll('"', "&quot;").replaceAll("<", "&lt;");
      return `<meta data-pagefind-filter="${name}[content]" content="${escaped}">`;
    }),
  ).join("");
}

try {
  const created = await createIndex();
  checkErrors(created, "Create Pagefind index");
  const { index } = created;

  for (const source of sources) {
    if ("source_path" in source) {
      const sourcePath = source.source_path;
      const html = await readFile(join(siteRoot, sourcePath), "utf8");
      const content = html.replace("</head>", () => filterMetadata(source.filters) + "</head>");
      const added = await index.addHTMLFile({ sourcePath, content });
      checkErrors(added, `Index ${sourcePath}`);
    } else {
      const added = await index.addCustomRecord(source);
      checkErrors(added, `Index title at ${source.url}`);
    }
  }

  const written = await index.writeFiles({ outputPath });
  checkErrors(written, `Write Pagefind index to ${outputPath}`);
} finally {
  await close();
}
