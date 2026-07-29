import { BrowserRouter, Routes, Route, Link } from "react-router-dom";
import { useEffect } from "react";
import { testBackend } from "./api";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Workout from "./pages/Workout";
import Diet from "./pages/Diet";
import BMI from "./pages/BMI";
import Progress from "./pages/Progress";
import Chatbot from "./pages/Chatbot";

function App() {
  useEffect(() => { testBackend().then((data) => {
  console.log(data.message); });
  }, []);
  const buttonStyle = {
  width: "200px",
  height: "60px",
  margin: "10px",
  borderRadius: "15px",
  border: "none",
  backgroundColor: "#0d6efd",
  color: "white",
  fontSize: "18px",
  fontWeight: "bold",
  cursor: "pointer",
  boxShadow: "0 4px 10px rgba(0,0,0,0.3)"
};
  return (
    <BrowserRouter>

    <h1 style={{ fontSize: "40px" }}>
  🏋️ AI Gym Fitness Assistant
</h1>

<h3>
  Your Personal AI Powered Fitness Coach
</h3>

<p>
  Workout • Diet • BMI • Progress • AI Chatbot
</p>

<hr />
      
<div
  style={{
    display: "flex",
    flexWrap: "wrap",
    justifyContent: "center",
    gap: "20px",
    marginTop: "30px",
  }}
>
  <Link to="/workout"><button style={buttonStyle}>💪 Workout</button></Link>

  <Link to="/diet"><button style={buttonStyle}>🥗 Diet</button></Link>

  <Link to="/bmi"><button style={buttonStyle}>⚖️ BMI Calculator</button></Link>

  <Link to="/progress"><button style={buttonStyle}>📈 Progress</button></Link>

  <Link to="/chatbot"><button style={buttonStyle}>🤖 AI Chatbot</button></Link>

  <Link to="/login"><button style={buttonStyle}>🔐 Login</button></Link>

  <Link to="/register"><button style={buttonStyle}>📝 Register</button></Link>


<hr />

        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/workout" element={<Workout />} />
          <Route path="/diet" element={<Diet />} />
          <Route path="/bmi" element={<BMI />} />
          <Route path="/progress" element={<Progress />} />
          <Route path="/chatbot" element={<Chatbot />} />

        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;