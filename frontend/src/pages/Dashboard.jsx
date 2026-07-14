import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/api";

export default function Dashboard() {
  const [url, setUrl] = useState("");
  const [urls, setUrls] = useState([]);

  const navigate = useNavigate();

  useEffect(() => {
    const token = localStorage.getItem("token");

    if (!token) {
      window.location.href = "/";
      return;
    }

    loadUrls();
  }, []);

  const loadUrls = async () => {
    try {
      const response = await api.get("/my-urls");
      setUrls(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  const createUrl = async () => {
    try {
      await api.post("/shorten", {
        original_url: url,
      });

      setUrl("");
      loadUrls();
    } catch (error) {
      alert("Failed to create URL");
    }
  };

  const deleteUrl = async (shortCode) => {
    try {
      const confirmed = window.confirm(
        "Delete this URL?"
      );

      if (!confirmed) return;

      await api.delete(`/${shortCode}`);

      loadUrls();
    } catch (error) {
      alert("Delete failed");
    }
  };

  const updateUrl = async (shortCode) => {
  const newUrl = prompt(
    "Enter new URL"
  );

  if (!newUrl) return;

  try {
    await api.put(
      `/${shortCode}`,
      {
        original_url: newUrl,
      }
    );

    loadUrls();

    alert("URL updated");
  } catch (error) {
    alert("Update failed");
  }
};

  const copyUrl = (shortCode) => {
    navigator.clipboard.writeText(
      `http://localhost:8000/${shortCode}`
    );

    alert("Short URL copied!");
  };

  const logout = () => {
    localStorage.removeItem("token");
    window.location.href = "/";
  };

  return (
    <div
      style={{
        padding: "20px",
        maxWidth: "900px",
        margin: "0 auto",
      }}
    >
      <h1>Dashboard</h1>

      <button
        onClick={logout}
        style={{
          marginBottom: "20px",
        }}
      >
        Logout
      </button>

      <br />

      <input
        value={url}
        onChange={(e) =>
          setUrl(e.target.value)
        }
        placeholder="Enter URL"
        style={{
          width: "400px",
          marginRight: "10px",
        }}
      />

      <button onClick={createUrl}>
        Shorten
      </button>

      <hr />

      {urls.length === 0 ? (
        <p>No URLs found</p>
      ) : (
        urls.map((item) => (
          <div
            key={item.short_code}
            style={{
              border: "1px solid #ddd",
              padding: "15px",
              marginBottom: "15px",
              borderRadius: "8px",
            }}
          >
            <p>
              <strong>Original URL:</strong>
            </p>

            <a
              href={item.original_url}
              target="_blank"
              rel="noreferrer"
              style={{
                wordBreak: "break-all",
              }}
            >
              Open Link
            </a>

            <p>
              <strong>Short Code:</strong>{" "}
              {item.short_code}
            </p>

            <button
              onClick={() =>
                navigate(
                  `/stats/${item.short_code}`
                )
              }
              style={{
                marginRight: "10px",
              }}
            >
              Stats
            </button>

            <button
              onClick={() =>
                copyUrl(item.short_code)
              }
              style={{
                marginRight: "10px",
              }}
            >
              Copy Short URL
            </button>

            <button
  onClick={() =>
    updateUrl(
      item.short_code
    )
  }
  style={{
    marginRight: "10px",
  }}
>
  Edit
</button>

            <button
              onClick={() =>
                deleteUrl(item.short_code)
              }
            >
              Delete
            </button>
          </div>
        ))
      )}
    </div>
  );
}