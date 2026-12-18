/**
 * Small frontend connector for the independent Ophis backend.
 * This file contains NO provider API key.
 *
 * Example:
 * await sendOphisMessage(
 *   [{ role: "user", content: "سلام" }],
 *   (token) => { assistantText += token; renderAssistantText(assistantText); }
 * );
 */
export async function sendOphisMessage(
  messages,
  onToken,
  backendUrl = "http://localhost:8000"
) {
  const response = await fetch(`${backendUrl}/api/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ messages })
  });

  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body.detail || `Ophis backend error (${response.status})`);
  }

  if (!response.body) {
    throw new Error("Streaming is not supported by this browser.");
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    const events = buffer.split("\n\n");
    buffer = events.pop() ?? "";

    for (const event of events) {
      const line = event.split("\n").find((item) => item.startsWith("data: "));
      if (!line) continue;

      const payload = JSON.parse(line.slice(6));
      if (payload.type === "delta") onToken?.(payload.content);
      if (payload.type === "error") throw new Error(payload.message);
      if (payload.type === "done") return;
    }
  }
}
