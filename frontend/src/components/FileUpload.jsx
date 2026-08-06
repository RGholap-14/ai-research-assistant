import "./FileUpload.css";

function FileUpload({ file, setFile, chatId }) {
  const uploadFile = async () => {
    if (!file) {
      alert("Select a PDF first.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);
    formData.append("chat_id", chatId);

    try {
      const response = await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      alert(data.message);
    } catch (err) {
      alert("Upload failed.");
    }
  };

  return (
    <div className="upload-card">

      <h3>📄 Upload Document</h3>

      <p>
        Drag & Drop or Browse your PDF
      </p>

      <input
        type="file"
        accept=".pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />

      {file && (
        <div className="selected-file">
          📄 {file.name}
        </div>
      )}

      <button
        className="upload-btn"
        onClick={uploadFile}
      >
        Upload Document
      </button>

    </div>
  );
}

export default FileUpload;