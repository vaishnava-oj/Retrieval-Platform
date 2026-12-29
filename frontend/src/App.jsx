
import { useState } from "react";
import "./App.css";

const API_BASE = "https://knowai-backend-o8bz.onrender.com";

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [status, setStatus] = useState("");
  const [conversationId, setConversationId] = useState(
  () => crypto.randomUUID()
);

  const sendMessage = async (e) => {
    e.preventDefault();

    if (!question.trim() || loading) return;

    const userQuestion = question.trim();

    setMessages((previous) => [
      ...previous,
      { role: "user", text: userQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(`${API_BASE}/query`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
           question: userQuestion,
          conversation_id: conversationId,
}),
      });

      if (!response.ok) {
        throw new Error("Unable to get a response from the server.");
      }

      const data = await response.json();

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          text: data.answer || "No answer received.",
          queryType: data.query_type,
          confidence: data.classification_confidence,
          evidence: data.evidence || [],
          clarification: data.requires_clarification,
        },
      ]);
    } catch (error) {
      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          text: `Connection error: ${error.message}. Check that your backend server is running.`,
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const uploadDocument = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    setUploading(true);
    setStatus("");

    try {
      const response = await fetch(`${API_BASE}/upload`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Upload failed.");
      }

      setStatus(
        `Successfully uploaded ${data.filename}. Chunks created: ${data.total_chunks}`
      );
    } catch (error) {
      setStatus(`Upload error: ${error.message}`);
    } finally {
      setUploading(false);
      e.target.value = "";
    }
  };

  const startVoiceInput = () => {
    const SpeechRecognition =
      window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
      setStatus("Voice input is not supported in this browser.");
      return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = "en-IN";
    recognition.start();

    recognition.onresult = (event) => {
      setQuestion(event.results[0][0].transcript);
    };

    recognition.onerror = () => {
      setStatus("Voice recognition could not complete. Please try again.");
    };
  };

  const speakAnswer = (text) => {
    if (!("speechSynthesis" in window)) {
      setStatus("Text-to-speech is not supported in this browser.");
      return;
    }

    window.speechSynthesis.cancel();
    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-IN";
    window.speechSynthesis.speak(speech);
  };

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">✦</div>
          <div>
            <h2>KnowAI</h2>
            <span>Knowledge Assistant</span>
          </div>
        </div>

        <button
          className="new-chat"
          onClick={() => {
            setMessages([]);
            setStatus("");
            setConversationId(crypto.randomUUID());
      }}
        >
          + New conversation
        </button>

        <div className="sidebar-section">
          <p className="section-label">WORKSPACE</p>
          <div className="sidebar-item">▤ &nbsp; Knowledge Retrieval</div>
          <div className="sidebar-item">◷ &nbsp; Recent conversations</div>
        </div>

        <div className="sidebar-bottom">
          <div className="status-dot"></div>
          Backend connection
          <span>API : 8000</span>
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <div>
            <span className="breadcrumb">Workspace / </span>
            <strong>AI Knowledge Assistant</strong>
          </div>
          <div className="online">
            <span></span> AI Assistant
          </div>
        </header>

        <section className="chat-area">
          {messages.length === 0 ? (
            <div className="welcome">
              <div className="welcome-icon">✦</div>
              <p className="eyebrow">YOUR INTELLIGENT KNOWLEDGE PARTNER</p>
              <h1>Ask anything about<br />your documents.</h1>
              <p className="welcome-description">
                Upload your documents and get clear answers backed by
                relevant information and source references.
              </p>

              <div className="suggestions">
                <button onClick={() => setQuestion("What is machine learning?")}>
                  What is machine learning?
                </button>
                <button onClick={() => setQuestion("Compare AI and ML")}>
                  Compare AI and ML
                </button>
                <button onClick={() => setQuestion("How does Python work?")}>
                  How does Python work?
                </button>
              </div>
            </div>
          ) : (
            <div className="messages">
              {messages.map((message, index) => (
                <div className={`message ${message.role}`} key={index}>
                  <div className="avatar">
                    {message.role === "user" ? "U" : "✦"}
                  </div>

                  <div className="message-content">
                    <strong>
                      {message.role === "user" ? "You" : "KnowAI"}
                    </strong>

                    <p>{message.text}</p>

                    {message.role === "assistant" && (
                      <>
                        {message.queryType && (
                          <div className="metadata">
                            <span>Type: {message.queryType}</span>
                            {message.confidence != null && (
                              <span>
                                Classification confidence:{" "}
                                {(message.confidence * 100).toFixed(0)}%
                              </span>
                            )}
                          </div>
                        )}

                        {message.evidence?.length > 0 && (
                          <div className="evidence">
                            <h4>Supporting evidence</h4>
                            {message.evidence.map((item, i) => (
                              <div className="evidence-item" key={i}>
                                <strong>
                                  {item.source || item.filename || "Document"}
                                </strong>
                                {item.text && <p>{item.text}</p>}
                                {item.distance != null && (
                                  <small>
                                    Retrieval distance:{" "}
                                    {Number(item.distance).toFixed(4)}
                                  </small>
                                )}
                              </div>
                            ))}
                          </div>
                        )}

                        <button
                          className="speak-button"
                          onClick={() => speakAnswer(message.text)}
                        >
                          🔊 Read answer
                        </button>
                      </>
                    )}
                  </div>
                </div>
              ))}

              {loading && (
                <div className="loading-message">KnowAI is thinking...</div>
              )}
            </div>
          )}
        </section>

        <footer className="composer-area">
          {status && <div className="status-message">{status}</div>}

          <div className="upload-row">
            <label className="upload-button">
              {uploading ? "Uploading..." : "＋ Upload document"}
              <input
                type="file"
                accept=".pdf,.docx,.txt,.csv"
                onChange={uploadDocument}
                disabled={uploading}
                hidden
              />
            </label>
            <span>PDF · DOCX · TXT · CSV</span>
          </div>

          <form className="composer" onSubmit={sendMessage}>
            <input
              type="text"
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Ask a question about your knowledge base..."
              disabled={loading}
            />

            <button
              type="button"
              className="voice-button"
              onClick={startVoiceInput}
              title="Voice input"
            >
              🎙
            </button>

            <button
              type="submit"
              className="send-button"
              disabled={loading || !question.trim()}
            >
              {loading ? "..." : "Send ↑"}
            </button>
          </form>

          <p className="footer-note">
            AI-generated answers are grounded in retrieved document evidence.
          </p>
        </footer>
      </main>
    </div>
  );
}

export default App;

