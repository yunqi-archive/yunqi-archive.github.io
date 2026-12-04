import fs from "node:fs";
import path from "node:path";

const args = process.argv.slice(2);
const show = args.includes("--show");
const [id, customTitle] = args.filter(x => x !== "--show");

if (!id || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(id)) {
  console.error("Use a lowercase project ID, e.g. home-mix");
  process.exit(1);
}

const title = customTitle || id.split("-")
  .map(s => s[0].toUpperCase() + s.slice(1))
  .join(" ");

const project = `src/content/projects/${id}.md`;
const images = `public/images/projects/${id}`;
const orderPath = "src/data/project-order.json";

const order = JSON.parse(
  fs.readFileSync(orderPath, "utf8")
);

if (!Array.isArray(order) ||
    !order.every(x => typeof x === "string")) {
  throw new Error("Unexpected project order format.");
}

if (fs.existsSync(project) || order.includes(id)) {
  throw new Error("Project already exists: " + id);
}

const content = fs.readFileSync(
  "templates/project.md", "utf8"
)
  .replace("__TITLE__", () => JSON.stringify(title))
  .replace("__YEAR__", String(new Date().getFullYear()))
  .replace("__DRAFT__", show ? "false" : "true");

fs.mkdirSync(path.dirname(project), { recursive: true });
fs.mkdirSync(images, { recursive: true });
fs.writeFileSync(project, content, { flag: "wx" });

order.push(id);
fs.writeFileSync(
  orderPath,
  JSON.stringify(order, null, 2) + "\n"
);

console.log("Project created:", title);
console.log("Content:", project);
console.log("Images:", images);
console.log("Status:", show ? "Visible" : "Draft");
