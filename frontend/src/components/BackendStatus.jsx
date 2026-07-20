function BackendStatus({ message, onConnect }) {
  return (
    <div>
      <button onClick={onConnect}>
        Connect Backend
      </button>

      <h2>{message}</h2>
    </div>
  );
}

export default BackendStatus;