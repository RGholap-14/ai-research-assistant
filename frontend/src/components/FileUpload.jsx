import { useState } from "react";
import { uploadPDF } from "../services/api";

function FileUpload() {
  const [file, setFile] = useState(null);

   const handleUpload = async () => {
        if (!file) return;

        try {
            const data = await uploadPDF(file);
            alert(
                    `Created ${data.chunks} chunks and ${data.embeddings} embeddings`
                  );// Log the number of embeddings from the backend

        } catch (error) {
            alert(error.message);
        }
        };
  return (
    <div>
      <input
        type="file"
        accept=".pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button onClick={handleUpload}>Upload PDF</button>

      {file && <p>Selected: {file.name}</p>}
    </div>
  );
}

export default FileUpload;

