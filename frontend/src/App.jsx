import { useState } from "react";
import Header from "./components/Header";
import ChatBox from "./components/ChatBox";
import ChatInput from "./components/ChatInput";
import BackendStatus from "./components/BackendStatus";
import { getHelloMessage } from "./services/api";
import { sendChatMessage } from "./services/api";
import FileUpload from "./components/FileUpload";

function App() {
  const [messages, setMessages] = useState([
    {
      sender: "AI",
      text: "Hello! Ask me anything."
    }
  ]);

  const [input, setInput] = useState("");
  const [chatId, setChatId] = useState(null);
  const [file, setFile] = useState(null);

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
      sender: "You",
      text: userMessage,
    },
  ]);

  setInput("");

  try {
    const data = await sendChatMessage(userMessage, chatId);

    setMessages((prev) => [
      ...prev,
      {
        sender: "AI",
        text: data.reply,
      },
    ]);
  } catch (error) {
    setMessages((prev) => [
      ...prev,
      {
        sender: "AI",
        text: "Something went wrong.",
      },
    ]);
  }
  };

  const handleNewChat = async () => {
      const response = await fetch("http://127.0.0.1:8000/new-chat", {
          method: "POST",
      });

      const data = await response.json();
      setChatId(data.chat_id);
      setFile(null);
      console.log("New Chat ID:", data.chat_id);
  };

  return (
    <div style={{ padding: "40px" }}>
      <Header />
      <FileUpload 
      chatId={chatId}
      file={file}
      setFile={setFile} />
      <ChatBox messages={messages} />

      <ChatInput
        input={input}
        setInput={setInput}
        onSend={sendMessage}
      />

      <button onClick={handleNewChat}>
          New Chat
      </button>
      <p>Current Chat: {chatId}</p>
    </div>
  );

}

export default App;