const API_URL = "http://127.0.0.1:8000";

export async function getChats() {
    const response = await fetch(`${API_URL}/chats`);

    if (!response.ok) {
        throw new Error("Failed to fetch chats");
    }

    return await response.json();
}

export async function getMessages(chatId) {
    const response = await fetch(
        `http://127.0.0.1:8000/messages?chat_id=${chatId}`
    );

    return await response.json();
}

export async function deleteChat(chatId) {

    await fetch(
        `http://127.0.0.1:8000/delete-chat?chat_id=${chatId}`,
        {
            method: "DELETE",
        }
    );

}