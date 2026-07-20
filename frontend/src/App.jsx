import { useState } from "react";
import Header from "./components/Header";
import ChatBox from "./components/ChatBox";
import ChatInput from "./components/ChatInput";
import BackendStatus from "./components/BackendStatus";
import { getHelloMessage } from "./services/api";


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

  const sendMessage = () => {
    if (!input.trim()) return;

    setMessages([
      ...messages,
      {
        sender: "You",
        text: input
      },
      {
        sender: "AI",
        text: "This is a mock response."
      }
    ]);

    setInput("");
  };

  return (
    <div style={{ padding: "40px" }}>
      <Header />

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