function ChatInput({
  input,
  setInput,
  onSend
}) {
  return (
    <div
      style={{
        display: "flex",
        marginTop: "20px",
        gap: "10px",
      }}
    >
      <input
        style={{ flex: 1 }}
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Type your question..."
      />

      <button onClick={onSend}>
        Send
      </button>
    </div>
  );
}

export default ChatInput;