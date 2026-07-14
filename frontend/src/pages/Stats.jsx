import { useParams } from "react-router-dom";
import { useEffect, useState } from "react";
import api from "../api/api";

export default function Stats() {
  const { shortCode } = useParams();

  const [stats, setStats] =
    useState(null);

  useEffect(() => {
    loadStats();
  }, []);

  const loadStats = async () => {
    const response =
      await api.get(
        `/stats/${shortCode}`
      );

    setStats(response.data);
  };

  if (!stats) {
    return <p>Loading...</p>;
  }

  return (
    <div>
      <h1>URL Stats</h1>

      <p>
        <strong>Original URL:</strong>
        {" "}
        {stats.original_url}
      </p>

      <p>
        <strong>Short Code:</strong>
        {" "}
        {stats.short_code}
      </p>

      <p>
        <strong>Clicks:</strong>
        {" "}
        {stats.clicks}
      </p>

      <p>
        <strong>Created At:</strong>
        {" "}
        {stats.created_at}
      </p>
    </div>
  );
}