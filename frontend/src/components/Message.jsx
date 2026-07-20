function Message({ sender, text }) {
  return (
    <div style={{ marginBottom: "12px" }}>
      <strong>{sender}:</strong> {text}
    </div>
  );
}

export default Message;