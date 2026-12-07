const dry = process.argv.includes("--dry-run");
const message = {
  topic: process.env.CLS_TOPIC_ID || "<TopicId>",
  messages: [{ key: "k1", value: JSON.stringify({ level: "INFO", message: "hello" }) }],
};
console.log(JSON.stringify(message, null, 2));
if (dry) {
  console.log("[dry-run] no message sent; install kafkajs for real sends.");
  process.exit(0);
}
console.log("Set APPLY=1 and configure broker to actually send; see README.");

