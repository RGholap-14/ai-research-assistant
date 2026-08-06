function Message({ role, content }) {
  return (
    <div style={{ marginBottom: "12px" }}>
      <strong>{role}:</strong> {content}
    </div>
  );
}

export default Message;