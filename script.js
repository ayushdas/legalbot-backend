async function sendMessage() {
  const input = document.getElementById("userInput");
  const chatbox = document.getElementById("chatbox");

  chatbox.innerHTML += `<p><b>You:</b> ${input.value}</p>`;

  const response = await fetch("https://YOUR_BACKEND_URL/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question: input.value })
  });

  const data = await response.json();
  chatbox.innerHTML += `<p><b>Bot:</b> ${data.answer}</p>`;
  input.value = "";
}
