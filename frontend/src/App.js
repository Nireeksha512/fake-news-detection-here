import React, { useState } from "react";
import "./App.css";

function App() {
  const [text, setText] = useState("");
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handlePredict = async () => {
    if (!text.trim()) {
      setResult("Please enter some news text!");
      return;
    }

    setLoading(true);
    setResult("");

    const response = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });

    const data = await response.json();

    setTimeout(() => {
      setResult(data.prediction);
      setLoading(false);
    }, 1500); // Delay for animation effect
  };

  return (
    <div className="cyber-container">
      <h1 className="cyber-title glitch">Fake News Detector 🔍⚡</h1>

      <textarea
        className="cyber-input"
        placeholder="Enter news text here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <button className="cyber-btn" onClick={handlePredict}>
        ANALYZE NEWS
      </button>

      {loading && (
        <div className="scanner">
          <div className="scan-line"></div>
          <p className="loading-text">Analyzing News...</p>
        </div>
      )}

      {result && !loading && (
        <div className="cyber-output glitch-text">
          <span className="label">RESULT:</span> {result}
        </div>
      )}
    </div>
  );
}

export default App;