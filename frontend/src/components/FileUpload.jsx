import { useEffect, useRef } from "react";
import { uploadDocument } from "../services/api";

function FileUpload({ chatId, file, setFile }) {
  
   const fileInputRef = useRef(null);  
     useEffect(() => {
        setFile(null);

        if (fileInputRef.current) {
            fileInputRef.current.value = "";
        }
    }, [chatId]);


   const handleUpload = async () => {
        if (!file) return;

        try {
            const data = await uploadDocument(file,chatId); // Pass the chatId to the uploadDocument function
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
        ref={fileInputRef}
        type="file"
        accept=".pdf,.doc,.docx,.xls,.xlsx,.txt,.csv,.ppt,.pptx"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button onClick={handleUpload}>Upload Document</button>

      {file && <p>Selected: {file.name}</p>}
    </div>
  );
}

export default FileUpload;

