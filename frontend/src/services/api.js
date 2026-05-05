const API_URL = "[localhost](http://localhost:5000/api)";

export async function uploadVideo(file) {
  const formData = new FormData();
  formData.append("video", file);
  const res = await fetch(`${API_URL}/upload`, {
    method: "POST", body: formData
  });
  return res.json();
}

export async function detectVideo(path) {
  const res = await fetch(`${API_URL}/detect`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ path })
  });
  return res.json();
}

export async function getLogs() {
  const res = await fetch(`${API_URL}/logs`);
  return res.json();
}
