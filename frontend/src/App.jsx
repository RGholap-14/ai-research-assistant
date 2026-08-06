import { useState,useEffect } from "react";
import Header from "./components/Header";
import ChatBox from "./components/ChatBox";
import ChatInput from "./components/ChatInput";
import BackendStatus from "./components/BackendStatus";
import { getHelloMessage } from "./services/api";
import { sendChatMessage } from "./services/api";
import FileUpload from "./components/FileUpload";
import { getChats,getMessages,deleteChat } from "./services/chatService";
import "./App.css";

function App() {
  const [messages, setMessages] = useState([
    {
      role: "AI",
      content: "Hello! Ask me anything."
    }
  ]);

  const [input, setInput] = useState("");
  const [chatId, setChatId] = useState(null);
  const [file, setFile] = useState(null);
  const [chats, setChats] = useState([]);

//   const getMessage = async () => {
//   try {
//     const data = await getHelloMessage();
//     setMessages(data.message);
//   } catch (error) {
//     setMessages(error.message);
//   }
// };

  const sendMessage = async () => {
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
    const data = await sendChatMessage(userMessage, chatId);

    setMessages((prev) => [
      ...prev,
      {
        role: "AI",
        content: data.reply,
      },
    ]);
  } catch (error) {
    setMessages((prev) => [
      ...prev,
      {
        role: "AI",
        content: "Something went wrong.",
      },
    ]);
  }
  };

  const handleNewChat = async () => {
    await createNewChat();

    setMessages([
        {
            role: "AI",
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
    const response = await fetch("http://127.0.0.1:8000/new-chat", {
        method: "POST",
    });

    const data = await response.json();

    setChatId(data.chat_id);

    return data.chat_id;
};

useEffect(() => {
    const initialize = async () => {

        const existingChats = await getChats();

        setChats(existingChats);

        if (existingChats.length > 0) {
            setChatId(existingChats[0].chat_id);
            loadConversation(existingChats[0].chat_id);
        } else {
            const newChatId = await createNewChat();
            setChatId(newChatId);
            await loadChats();
        }
    };

    initialize();
}, []);

const loadConversation = async (chatId) => {

    const data = await getMessages(chatId);

    const formatted = data.map((msg) => ({
        role: msg.role,
        content: msg.content,
    }));

    setMessages(formatted);

};

  return (
  <div className="app">

    {/* Sidebar */}
    <div className="sidebar">
      <button style={{ background: "green", color: "white", border: "none", padding: "10px 20px", cursor: "pointer" }} onClick={handleNewChat}>
        + New Chat
      </button>

      <hr />

      <h3>Chats</h3>

      {chats.map((chat) => (
        <div
key={chat.chat_id}
className={`chat-card ${
chat.chat_id === chatId ? "active-chat" : ""
}`}
>

<div
className="chat-info"
onClick={()=>{
setChatId(chat.chat_id);
loadConversation(chat.chat_id);
}}
>

<div className="chat-title">
💬 {chat.title}
</div>

<div className="chat-date">
{chat.created_at}
</div>

</div>

<button
className="delete-btn"
onClick={async()=>{

await deleteChat(chat.chat_id);

await loadChats();

if(chat.chat_id===chatId){
handleNewChat();
}

}}
>

🗑

</button>

</div>

      ))}
      
    </div>

   
    {/* Main Area */}
<div className="main">

    <div className="header-section">
        <Header />
    </div>

    <div className="upload-section">
        <FileUpload
            chatId={chatId}
            file={file}
            setFile={setFile}
        />
    </div>

    <div className="chat-section">
        <ChatBox messages={messages} />
    </div>

    <div className="input-section">
        <ChatInput
            input={input}
            setInput={setInput}
            onSend={sendMessage}
        />

        <button
            className="clear-btn"
            onClick={clearChat}
        >
            🗑 Clear Chat
        </button>

        {/* Remove this later */}
        <p>Current Chat: {chatId}</p>

    </div>

</div>

  </div>
  );
}

export default App;