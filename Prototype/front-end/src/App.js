import React, { useState, useEffect } from 'react';
import { v4 as uuidv4 } from 'uuid';
import './App.css';
import { db, ref, onValue } from './firebase';

function App() {
  const [user, setUser] = useState(null); // stores current user
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loginName, setLoginName] = useState('');
  const [displayLang, setDisplayLang] = useState("original");
  const [showCensored, setShowCensored] = useState(true);


  const BACKEND_URL = "https://0fe246f5450e.ngrok-free.app";

  const handleLogin = () => {
    if (loginName.trim() === '') return;
    setUser(loginName.trim());
  };

  const sendMessage = async () => {
    if (input.trim() === '') return;
    const newMessage = {
      id: uuidv4(),
      user,
      text: input,
      time: new Date().toLocaleTimeString(),
    };
    try {
      await fetch(`${BACKEND_URL}/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(newMessage),
      });
      setInput('');
    } catch (error) {
      console.error("Error sending message:", error);
    }
  };

  function toSeconds(timeStr) {
    const [time, modifier] = timeStr.split(" ");
    let [hours, minutes, seconds] = time.split(":").map(Number);

    if (modifier === "PM" && hours !== 12) hours += 12;
    if (modifier === "AM" && hours === 12) hours = 0;

    return hours * 3600 + minutes * 60 + seconds;
  }
 

  useEffect(() => {
    const messagesRef = ref(db, '/messages');
    const unsubscribe = onValue(messagesRef, (snapshot) => {
      const data = snapshot.val();
      const messageList = data ? Object.values(data) : [];
      setMessages(messageList);
  });

  return () => unsubscribe();
  }, []);

  if (!user) {
    // Login screen
    return (
      <div style={styles.container}>
        <h2 style={styles.header}>Enter Your MMO Username</h2>
        <input
          style={styles.input}
          value={loginName}
          onChange={e => setLoginName(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && handleLogin()}
          placeholder="e.g., Knight42"
        />
        <button onClick={handleLogin} style={styles.button}>Login</button>
      </div>
    );
  }



  return (
    <div style={styles.container}>
      <h2 style={styles.header}>MMO Chat – Welcome, {user}</h2>
      <div style={styles.chatBox}>
        {[...messages]
          .sort((a, b) => toSeconds(a.time) - toSeconds(b.time))
          .map(msg => (
            <div key={msg.id} style={styles.message}>
              <span style={styles.time}>[{msg.time}]</span>{' '}
              <span
                style={{
                  ...styles.user,
                  color: msg.username === user ? '#e76f51' : '#2a9d8f'
                }}
              >
                {msg.username}:
              </span>{' '}
              <span>
                {displayLang === "original"
                  ? (showCensored ? msg.censor_text || msg.text : msg.text)
                  : (showCensored
                      ? msg.censor_translated?.[displayLang] || msg.translated_text?.[displayLang]
                      : msg.translated_text?.[displayLang] || "(No translation)")
                }
              </span>
            </div>
        ))}
      </div>

      <div style={styles.inputArea}>
        <input
          style={styles.input}
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && sendMessage()}
          placeholder="Type your message..."
        />
        <button onClick={sendMessage} style={styles.button}>Send</button>
      </div>

      <div style={{ marginBottom: 10 }}>
        <label>Display Language: </label>
        <select
          value={displayLang}
          onChange={e => setDisplayLang(e.target.value)}
          style={{ padding: 6, borderRadius: 4 }}
        >
          <option value="original">Original</option>
          <option value="en">English</option>
          <option value="vi">Vietnamese</option>
          <option value="fr">French</option>
        </select>
      </div>
    </div>
  );
}

const styles = {
  container: {
    padding: 20,
    fontFamily: 'Arial, sans-serif',
    maxWidth: 600,
    margin: 'auto',
  },
  header: {
    textAlign: 'center',
    marginBottom: 20,
  },
  chatBox: {
    border: '1px solid #ccc',
    borderRadius: 8,
    padding: 10,
    height: 300,
    overflowY: 'scroll',
    backgroundColor: '#f9f9f9',
    marginBottom: 10,
  },
  message: {
    marginBottom: 6,
  },
  time: {
    color: 'gray',
    marginRight: 4,
  },
  user: {
    fontWeight: 'bold',
  },
  inputArea: {
    display: 'flex',
  },
  input: {
    flex: 1,
    padding: 8,
    borderRadius: 4,
    border: '1px solid #ccc',
    marginRight: 8,
  },
  button: {
    padding: '8px 16px',
    backgroundColor: '#2a9d8f',
    color: 'white',
    border: 'none',
    borderRadius: 4,
    cursor: 'pointer',
  },
};

export default App;
