const form = document.getElementById("chatForm");
const promptBox = document.getElementById("prompt");
const messagesEl = document.getElementById("messages");
const errorEl = document.getElementById("error");
const sendBtn = document.getElementById("send");
const usageEl = document.getElementById("usage");
let history = [];

function addMessage(role, content) {
  const welcome = messagesEl.querySelector(".welcome");
  if (welcome) welcome.remove();
  const bubble = document.createElement("div");
  bubble.className = `message ${role}`;
  const who = document.createElement("div");
  who.className = "who";
  who.textContent = role === "user" ? "YOU" : "NOVA AI";
  const body = document.createElement("div");
  body.textContent = content;
  bubble.append(who, body);
  messagesEl.appendChild(bubble);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const text = promptBox.value.trim();
  if (!text) return;
  errorEl.textContent = "";
  usageEl.textContent = "";
  history.push({role:"user", content:text});
  addMessage("user", text);
  promptBox.value = "";
  sendBtn.disabled = true;
  sendBtn.textContent = "Thinking...";
  try {
    const response = await fetch("/api/chat", {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body:JSON.stringify({
        messages:history,
        instruction:document.getElementById("instruction").value,
        json_mode:document.getElementById("jsonMode").checked
      })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Request failed.");
    history.push({role:"assistant", content:data.answer});
    addMessage("assistant", data.answer);
    if (data.usage) usageEl.textContent =
      `Tokens used · prompt ${data.usage.prompt_tokens} · response ${data.usage.completion_tokens} · total ${data.usage.total_tokens}`;
  } catch (err) {
    errorEl.textContent = err.message;
    history.pop(); // remove unanswered user turn so the next request remains valid
  } finally {
    sendBtn.disabled = false;
    sendBtn.textContent = "Send ↑";
    promptBox.focus();
  }
});

document.getElementById("newChat").addEventListener("click", () => {
  history = [];
  messagesEl.innerHTML = '<div class="welcome"><div class="spark">✦</div><h2>How can I help you today?</h2><p>Try asking a question, requesting a summary, or getting help with code.</p></div>';
  errorEl.textContent = "";
  usageEl.textContent = "";
});
promptBox.addEventListener("keydown", e => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    form.requestSubmit();
  }
});
