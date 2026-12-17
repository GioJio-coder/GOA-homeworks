import { useEffect, useState } from "react";
import "./App.css";

const U = "http://127.0.0.1:8000/api/todos/";

export default function App() {
    const [todos, setTodos] = useState([]);
    const [title, setTitle] = useState("");
    const [eId, setEId] = useState(null);
    const [eText, setEText] = useState("");

    useEffect(() => { fetch(U).then(r => r.json()).then(setTodos); }, []);

    const api = (m, b, id = "") => fetch(U + id, { method: m, headers: { "Content-Type": "application/json" }, body: b && JSON.stringify(b) });

    const add = async e => {
        e.preventDefault();
        if (!title.trim()) return;
        setTodos([await (await api("POST", { title })).json(), ...todos]);
        setTitle("");
    };

    const patch = async (id, b) => {
        const up = await (await api("PATCH", b, `${id}/`)).json();
        setTodos(todos.map(t => t.id === id ? up : t));
        setEId(null);
    };

    const del = async id => {
        await api("DELETE", null, `${id}/`);
        setTodos(todos.filter(t => t.id !== id));
    };

    return (
        <div className="box">
            <h2>Todo ({todos.filter(t => !t.completed).length})</h2>
            <form onSubmit={add}><input value={title} onChange={e => setTitle(e.target.value)} /><button>+</button></form>
            <ul>{todos.map(t => <li key={t.id}>{eId === t.id ? <><input value={eText} onChange={e => setEText(e.target.value)} /><button onClick={() => patch(t.id, { title: eText })}>✓</button></> : <><span className={t.completed ? "done" : ""} onClick={() => patch(t.id, { completed: !t.completed })}>{t.title}</span><div><button onClick={() => { setEId(t.id); setEText(t.title); }}>✎</button><button onClick={() => del(t.id)}>✕</button></div></>}</li>)}</ul>
        </div>
    );
}