import Message from "./Message";

function ChatBox({ messages }) {
  return (
    <div
      style={{
        border: "1px solid gray",
        padding: "20px",
        minHeight: "250px",
        marginTop: "20px",
      }}
    >
      {messages.map((msg, index) => (
        <Message
          key={index}
          sender={msg.role}
          text={msg.content}
        />
      ))}
    </div>
  );
}

export default ChatBox;