import "./ChatBox.css";

function ChatBox({ messages }) {
  return (
    <div className="chat-container">
      {messages.map((msg, index) => (
        <div
          key={index}
          className={
            msg.role === "user"
              ? "message-row user"
              : "message-row assistant"
          }
        >
          <div className="sender">
            {msg.role === "user" ? "👤 You" : "🤖 Assistant"}
          </div>

          <div
            className={
              msg.role === "user"
                ? "message user-message"
                : "message assistant-message"
            }
          >
            {msg.content}
          </div>
        </div>
      ))}
    </div>
  );
}

export default ChatBox;