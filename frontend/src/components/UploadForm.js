import React, { useState } from "react";
import axios from "axios";

function UploadForm({ setForecast }) {
  const [file, setFile] = useState(null);

  const handleUpload = async () => {
    const formData = new FormData();
    formData.append("file", file);

    const res = await axios.post("http://127.0.0.1:5000/upload", formData);
    setForecast(res.data.forecast);
  };

  return (
    <div>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload}>Upload & Forecast</button>
    </div>
  );
}

export default UploadForm;