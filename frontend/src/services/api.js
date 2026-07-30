const BASE_URL = "http://127.0.0.1:8000";

export async function getHelloMessage() {
  const response = await fetch(`${BASE_URL}/hello`);

  if (!response.ok) {
    throw new Error("Failed to connect to backend");
  }

  return response.json();
}

export async function sendChatMessage(message, chatId) {
  const response = await fetch(`${BASE_URL}/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ message, chat_id: chatId }),
  });

  if (!response.ok) {
    throw new Error("Failed to send message");
  }

  return response.json();
}

export async function uploadDocument(file,chatId) {
  const formData = new FormData();
  formData.append("file", file);
  formData.append("chat_id", chatId);

  const response = await fetch("http://127.0.0.1:8000/upload", {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    throw new Error("File upload failed");
  }

  return response.json();
}