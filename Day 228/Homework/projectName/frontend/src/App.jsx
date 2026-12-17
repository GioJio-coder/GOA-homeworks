import { useState } from "react";

const API = "http://127.0.0.1:8000/auth";
const csrf = () => document.cookie.split("; ").find(r => r.startsWith("csrftoken="))?.split("=")[1] || "";
const post = (p, body) => fetch(API + p, { method: "POST", credentials: "include", headers: { "Content-Type": "application/json", "X-CSRFToken": csrf() }, body: JSON.stringify(body) }).then(r => r.json());

export default function App() {
    const [email, setEmail] = useState(""), [code, setCode] = useState(""), [pw, setPw] = useState(""), [msg, setMsg] = useState("");
    const run = (fn) => async (e) => { e.preventDefault(); setMsg((await fn()).message || ""); };

    return (
        <div style={{ maxWidth: 320, margin: "40px auto", display: "grid", gap: 8 }}>
            <form onSubmit={run(() => post("/forgot-password/", { email: email.trim() }))} style={{ display: "flex", gap: 6 }}>
                <input type="email" placeholder="email" value={email} onChange={e => setEmail(e.target.value)} required />
                <button>Send</button>
            </form>
            <form onSubmit={run(() => post("/reset-password/", { user_verification_code: code.trim(), new_password: pw }))} style={{ display: "grid", gap: 6 }}>
                <input placeholder="code" value={code} onChange={e => setCode(e.target.value)} required />
                <input type="password" placeholder="new password" value={pw} onChange={e => setPw(e.target.value)} required />
                <button>Reset</button>
            </form>
            {msg && <p>{msg}</p>}
        </div>
    );
}