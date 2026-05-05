import React, { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState(null);
  const [logs, setLogs] = useState([]);
  const [alerts, setAlerts] = useState([]);

  const API_URL = "http://localhost:5000/api";

  const handleUpload = async () => {
    if (!file) {
      alert("Please select a video");
      return;
    }

    const formData = new FormData();
    formData.append("video", file);

    const uploadRes = await fetch(`${API_URL}/upload`, {
      method: "POST",
      body: formData,
    });

    const uploadData = await uploadRes.json();

    const detectRes = await fetch(`${API_URL}/detect`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ path: uploadData.path }),
    });

    const detections = await detectRes.json();
    setAlerts(detections.map((d) => d.caption));

    const logsRes = await fetch(`${API_URL}/logs`);
    const logsData = await logsRes.json();
    setLogs(logsData);
  };

  useEffect(() => {
    fetch(`${API_URL}/logs`)
      .then((res) => res.json())
      .then((data) => setLogs(data));
  }, []);

  return (
    <div className="dashboard">
      <h2>🚦 VisionGate X Dashboard</h2>

      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload}>Process Video</button>

      <h3>⚠️ Alerts</h3>
      {alerts.map((a, i) => (
        <p key={i}>{a}</p>
      ))}

      <h3>📊 Logs</h3>
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Type</th>
            <th>Helmet</th>
            <th>Plate</th>
            <th>Caption</th>
            <th>Time</th>
          </tr>
        </thead>
        <tbody>
          {logs.map((log) => (
            <tr key={log.id}>
              <td>{log.id}</td>
              <td>{log.vehicle_type}</td>
              <td>{log.helmet}</td>
              <td>{log.plate}</td>
              <td>{log.caption}</td>
              <td>{log.timestamp}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default App;