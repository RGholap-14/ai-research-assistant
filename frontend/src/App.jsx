import { useState,useEffect,useRef  } from "react";
import Header from "./components/Header";
import ChatBox from "./components/ChatBox";
import ChatInput from "./components/ChatInput";
import BackendStatus from "./components/BackendStatus";
import { getHelloMessage } from "./services/api";
import { sendChatMessage } from "./services/api";
import FileUpload from "./components/FileUpload";
import { getChats,getMessages,deleteChat } from "./services/chatService";


function App() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content: "Hello! Ask me anything."
    }
  ]);

  const [input, setInput] = useState("");
  const [chatId, setChatId] = useState(null);
  const [file, setFile] = useState(null);
  const [chats, setChats] = useState([]);
  const initialized = useRef(false);

//   const getMessage = async () => {
//   try {
//     const data = await getHelloMessage();
//     setMessages(data.message);
//   } catch (error) {
//     setMessages(error.message);
//   }
// };

  const sendMessage = async () => {

  let currentChatId = chatId;

  if (!currentChatId) {
      currentChatId = await createNewChat();
      setChatId(currentChatId);
      await loadChats();
  }

  if (!input.trim()) return;

  const userMessage = input;

  setMessages((prev) => [
    ...prev,
    {
      role: "user",
      content: userMessage,
    },
  ]);

  setInput("");

  try {
    const data = await sendChatMessage(userMessage, currentChatId);

    setMessages((prev) => [
      ...prev,
      {
        role: "assistant",
        content: data.reply,
      },
    ]);
  } catch (error) {
    setMessages((prev) => [
      ...prev,
      {
        role: "assistant",
        content: "Something went wrong.",
      },
    ]);
  }
  };

  const handleNewChat = async () => {
    await createNewChat();

    setMessages([
        {
            role: "assistant",
            content: "Hello! Ask me anything."
        }
    ]);

    setFile(null);

    await loadChats();
};


const clearChat = async () => {
    if (!chatId)
      alert("No active chat."); 
      return;

    await fetch("http://127.0.0.1:8000/clear-chat?chat_id=" + chatId, {
        method: "DELETE"
    });

    setMessages([]);

    if (fileInputRef.current) {
        fileInputRef.current.value = "";
    }

    setSelectedFile(null);

    alert("Chat cleared successfully!");
};

const loadChats = async () => {
    try {
        const data = await getChats();
        setChats(data);
    } catch (err) {
        console.error(err);
    }
};

const createNewChat = async () => {
    console.log("createNewChat called");
    const response = await fetch("http://127.0.0.1:8000/new-chat", {
        method: "POST",
    });

    const data = await response.json();

    console.log("Created chat:", data.chat_id);

    setChatId(data.chat_id);

    return data.chat_id;
};

useEffect(() => {
    console.log("useEffect running");

    if (initialized.current) {
      console.log("Already initialized.");
      return;}

    initialized.current = true;

    const initialize = async () => {
        await loadChats();
    };

    initialize();
}, []);

useEffect(() => {
    console.log("chatId changed:", chatId);
}, [chatId]);

const loadConversation = async (chatId) => {
  const messages = await getMessages(chatId);
  setMessages(messages);
};

  return (
  <div style={{ display: "flex", height: "100vh" }}>

    {/* Sidebar */}
    <div
      style={{
        width: "250px",
        borderRight: "1px solid #ccc",
        padding: "20px",
      }}
    >
      <button onClick={handleNewChat}>
        + New Chat
      </button>

      <hr />

      <h3>Chats</h3>

      {chats.map((chat) => (
        <div
    key={chat.chat_id}
    style={{
        padding: "10px",
        marginBottom: "10px",
        border: "1px solid #ddd",
    }}
>

    <div
        onClick={() => setChatId(chat.chat_id)}
        style={{ cursor: "pointer" }}
    >
        <strong>{chat.title}</strong>
        <br />
        <small>{chat.created_at}</small>
    </div>

    <button
        onClick={async () => {

            await deleteChat(chat.chat_id);

            await loadChats();

            if (chat.chat_id === chatId) {
                handleNewChat();
            }

        }}
    >
        🗑 Delete
    </button>

    </div>
      ))}
      
    </div>

    {/* Main Area */}
    <div style={{ flex: 1, padding: "40px" }}>

      <Header />

      <FileUpload
        chatId={chatId}
        file={file}
        setFile={setFile}
      />

      <ChatBox messages={messages} />

      <ChatInput
        input={input}
        setInput={setInput}
        onSend={sendMessage}
      />

      <button onClick={clearChat}>
        Clear Chat
      </button>

      <p>Current Chat: {chatId}</p>

    </div>

  </div>
);

}

export default App;