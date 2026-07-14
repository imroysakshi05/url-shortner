import { useEffect, useState } from "react";
import api from "../api/api";

export default function AdminDashboard() {
  const [stats, setStats] = useState(null);
  const [urls, setUrls] = useState([]);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const statsResponse =
        await api.get("/admin/stats");

      const urlsResponse =
        await api.get("/admin/urls");

      setStats(statsResponse.data);
      setUrls(urlsResponse.data);
    } catch (error) {
      alert("Admin access required");
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>Admin Dashboard</h1>

      {stats && (
        <>
          <h3>
            Total Users:
            {" "}
            {stats.total_users}
          </h3>

          <h3>
            Total URLs:
            {" "}
            {stats.total_urls}
          </h3>
        </>
      )}

      <hr />

      <h2>All URLs</h2>

      {urls.map((url) => (
        <div
          key={url.id}
          style={{
            border: "1px solid #ddd",
            padding: "10px",
            marginBottom: "10px",
          }}
        >
          <p>
            <strong>ID:</strong>
            {" "}
            {url.id}
          </p>

          <p>
            <strong>Owner ID:</strong>
            {" "}
            {url.owner_id}
          </p>

          <p>
            <strong>Original URL:</strong>
            {" "}
            {url.original_url}
          </p>

          <p>
            <strong>Short Code:</strong>
            {" "}
            {url.short_code}
          </p>

          <p>
            <strong>Clicks:</strong>
            {" "}
            {url.clicks}
          </p>
        </div>
      ))}
    </div>
  );
}