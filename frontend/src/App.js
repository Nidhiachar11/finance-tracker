import React, { useState } from "react";
import UploadForm from "./components/UploadForm";
import Insights from "./components/Insights";

function App() {
  const [forecast, setForecast] = useState([]);

  return (
    <div className="App" style={{ padding: "20px" }}>
      <h1>📊 Personal Finance Tracker</h1>
      <UploadForm setForecast={setForecast} />
      <Insights forecast={forecast} />
    </div>
  );
}

export default App;