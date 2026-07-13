import { useState } from "react";
import { Link } from "react-router-dom";
import api from "../api";
import Input from "../Components/Input";

function ForgotPassword() {
  const [email, setEmail] = useState("");
  const [message, setMessage] = useState({ text: "", type: "" });
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();
    setMessage({ text: "", type: "" });
    setLoading(true);

    try {
      const res = await api.post("/forgot-password", { email });
      // In a real app, we would just show a success message.
      // For this demo, the API actually returns a mock reset token we can use directly.
      if (res.data.reset_token) {
        setMessage({ 
          text: `Reset link generated! For this demo, copy this token to reset your password: ${res.data.reset_token.substring(0,20)}... (Check console for full token)`, 
          type: "success" 
        });
        console.log("DEMO RESET TOKEN:", res.data.reset_token);
      } else {
        setMessage({ text: res.data.message, type: "success" });
      }
    } catch (err) {
      setMessage({
        text: err.response?.data?.detail || "Something went wrong. Please try again.",
        type: "error",
      });
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="card">
      <div className="card-header">
        <div className="icon-wrapper">
          <svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <path d="M21 2l-2 2m-7.61 7.61a5.5 5.5 0 1 1-7.778 7.778 5.5 5.5 0 0 1 7.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"/>
          </svg>
        </div>
        <h1>Forgot Password</h1>
        <p>Enter your email to receive a reset link</p>
      </div>

      <form onSubmit={handleSubmit}>
        <Input
          label="EMAIL ADDRESS"
          type="email"
          name="email"
          placeholder="you@example.com"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          icon={
            <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <rect width="20" height="16" x="2" y="4" rx="2"/>
              <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>
            </svg>
          }
        />

        {message.text && (
          <div className={`message ${message.type}`}>
            {message.type === 'error' && (
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <circle cx="12" cy="12" r="10"/>
                <line x1="12" x2="12" y1="8" y2="12"/>
                <line x1="12" x2="12.01" y1="16" y2="16"/>
              </svg>
            )}
            {message.text}
          </div>
        )}

        <button className="btn" type="submit" disabled={loading}>
          {loading ? "Sending..." : "Send Reset Link"}
        </button>
      </form>

      <p className="switch-text">
        Remembered your password? <Link to="/login">Sign In</Link>
      </p>
    </div>
  );
}

export default ForgotPassword;
