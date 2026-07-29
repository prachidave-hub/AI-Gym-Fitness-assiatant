import { useState } from "react";

function Workout() {
  const [goal, setGoal] = useState("");
  const [workout, setWorkout] = useState([]);

  const handleWorkout = async (e) => {
    e.preventDefault();
  };
      const startTrainer = async () => {

    try {
      const response = await fetch("http://127.0.0.1:5000/api/start-pushup");

      const data = await response.json();

      alert(data.message);
    }
    catch (error)
    {
      alert("trainer Start Failed");
    }
  };
    

  return (
    <div style={{ textAlign: "center", marginTop: "30px" }}>
      <h2>Workout Planner</h2>

      <form onSubmit={handleWorkout}>
        <select
          value={goal}
          onChange={(e) => setGoal(e.target.value)}
        >
          <option value="">Select Goal</option>
          <option value="weight_loss">Weight Loss</option>
          <option value="weight_gain">Weight Gain</option>
          <option value="muscle_gain">Muscle Gain</option>
        </select>

        <br /><br />

        <button type="submit">Get Workout Plan</button>

        <br /> <br />

        <button onClick={startTrainer}> Start AI Trainer </button>
      </form>

      <br />

      {workout.map((item, index) => (
        <p key={index}>{item}</p>
      ))}
    </div>
  );
}

export default Workout;