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
    const data = await sendChatMessage(userMessage);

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

  return (
    <div style={{ padding: "40px" }}>
      <Header />
      <FileUpload />
      <ChatBox messages={messages} />

      <ChatInput
        input={input}
        setInput={setInput}
        onSend={sendMessage}
      />
    </div>
  );

}

export default App;