const BASE_URL = "http://127.0.0.1:8000";

export async function getHelloMessage() {
  const response = await fetch(`${BASE_URL}/hello`);

  if (!response.ok) {
    throw new Error("Failed to connect to backend");
  }

  return response.json();
}