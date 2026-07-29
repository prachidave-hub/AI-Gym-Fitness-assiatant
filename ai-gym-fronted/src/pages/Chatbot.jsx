import { useState } from "react";

function Chatbot() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const handleChat = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch("http://127.0.0.1:5000/api/chatbot", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: question,
        }),
      });

      const data = await response.json();

      if (data.success) {
        setAnswer(data.answer);
      }

      else {
        setAnswer("No response from AI");
      }

    } catch (error) {
      alert("Server Connection Error");
      console.log(error);
    }
  };

  return (
    <div style={{ textAlign: "center", marginTop: "30px" }}>
      <h2>AI Fitness Chatbot</h2>

      <form onSubmit={handleChat}>
        <input
          type="text"
          placeholder="Ask your fitness question..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          style={{ width: "300px" }}
        />

        <br /><br />

        <button type="submit">Ask AI</button>
      </form>

      <br />

      <h3>{answer}</h3>
    </div>
  );
}

export default Chatbot;