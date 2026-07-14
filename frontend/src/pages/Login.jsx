import { useState } from "react";
import api from "../api/api";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] =
    useState("");

  const login = async () => {
    try {
      const form =
        new URLSearchParams();

      form.append(
        "username",
        email
      );

      form.append(
        "password",
        password
      );

      const response =
        await api.post(
          "/auth/login",
          form,
          {
            headers: {
              "Content-Type":
                "application/x-www-form-urlencoded",
            },
          }
        );

      localStorage.setItem(
        "token",
        response.data.access_token
      );

      window.location.href =
        "/dashboard";
    } catch (err) {
      alert("Login failed");
    }
  };

  return (
    <div>
      <h1>Login</h1>

      <input
        placeholder="Email"
        value={email}
        onChange={(e) =>
          setEmail(e.target.value)
        }
      />

      <br />

      <input
        type="password"
        placeholder="Password"
        value={password}
        onChange={(e) =>
          setPassword(e.target.value)
        }
      />

      <br />

      <button onClick={login}>
        Login
      </button>
    </div>
  );
}