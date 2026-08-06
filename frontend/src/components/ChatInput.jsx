import "./ChatInput.css";

function ChatInput({ input, setInput, onSend }) {
  return (
    <div className="input-container">

      <input
        className="chat-input"
        type="text"
        placeholder="Ask anything about your document..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter") {
            onSend();
          }
        }}
      />

      <button
        className="send-button"
        onClick={onSend}
      >
        ➤
      </button>

    </div>
  );
}

export default ChatInput;