const lines = ["INFO hello from a lightweight shipper", "ERROR something failed"];
const payload = lines.map((line, i) => ({
  Time: Math.floor(Date.now() / 1000),
  Contents: [
    { Key: "level", Value: line.split(" ")[0] },
    { Key: "message", Value: line.split(" ").slice(1).join(" ") },
  ],
}));
console.log(JSON.stringify({ TopicId: process.env.CLS_TOPIC_ID || "<TopicId>", LogGroupList: [{ Logs: payload }] }, null, 2));
if (process.argv.includes("--dry-run")) {
  console.log("[dry-run] payload only.");
}

