import React, { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const selected = e.target.files[0];
    setFile(selected);
    setPreview(URL.createObjectURL(selected));
    setResult("");
  };

  const handleUpload = async () => {
    if (!file) {
      alert("Upload image first");
      return;
    }

    setLoading(true);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();
      setResult(`${data.disease} (${data.confidence}%)`);
    } catch (err) {
      alert("Backend error ❌");
    }

    setLoading(false);
  };

  return (
    <div style={styles.container}>
      <div style={styles.overlay}>
        <div style={styles.card}>
          <h1 style={styles.title}>🌿 Smart Plant Doctor</h1>
          <p style={styles.subtitle}>Upload a leaf image to detect disease</p>

          <input type="file" onChange={handleChange} style={styles.input} />

          {preview && (
            <div style={styles.imageBox}>
              <img src={preview} alt="preview" style={styles.image} />
            </div>
          )}

          <button onClick={handleUpload} style={styles.button}>
            🔍 Analyze
          </button>

          {loading && <p style={styles.loading}>Analyzing...</p>}

          {result && (
            <div style={styles.resultBox}>
              <h3>Result:</h3>
              <p>{result}</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

const styles = {
  container: {
    height: "100vh",
    backgroundImage:
      "url('https://images.unsplash.com/photo-1501004318641-b39e6451bec6')",
    backgroundSize: "cover",
    backgroundPosition: "center",
  },
  overlay: {
    backgroundColor: "rgba(0,0,0,0.5)",
    height: "100%",
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
  },
  card: {
    background: "white",
    padding: "30px",
    borderRadius: "15px",
    width: "350px",
    textAlign: "center",
    boxShadow: "0 10px 30px rgba(0,0,0,0.4)",
  },
  title: {
    marginBottom: "10px",
    color: "#2e7d32",
  },
  subtitle: {
    marginBottom: "15px",
    fontSize: "14px",
    color: "gray",
  },
  input: {
    marginBottom: "15px",
  },
  imageBox: {
    marginBottom: "15px",
  },
  image: {
    width: "100%",
    borderRadius: "10px",
  },
  button: {
    padding: "10px",
    width: "100%",
    background: "#2e7d32",
    color: "white",
    border: "none",
    borderRadius: "5px",
    fontSize: "16px",
    cursor: "pointer",
  },
  loading: {
    marginTop: "10px",
    color: "orange",
  },
  resultBox: {
    marginTop: "15px",
    padding: "10px",
    background: "#e8f5e9",
    borderRadius: "8px",
    color: "#2e7d32",
    fontWeight: "bold",
  },
};

export default App;