import { useState } from "react";

function Progress() {
  const [weight, setWeight] = useState("");
  const [records, setRecords] = useState([]);

  const handleProgress = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch("http://127.0.0.1:5000/api/progress", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ weight }),
      });

      const data = await response.json();

      if (data.success) {
        setRecords(data.records);
        setWeight("");
      }
    } catch (error) {
      alert("Server Connection Error");
      console.log(error);
    }
  };

  return (
    <div style={{ textAlign: "center", marginTop: "30px" }}>
      <h2>Progress Tracker</h2>

      <form onSubmit={handleProgress}>
        <input
          type="number"
          placeholder="Enter Weight"
          value={weight}
          onChange={(e) => setWeight(e.target.value)}
        />
        <br /><br />

        <button type="submit">Save Progress</button>
      </form>

      <br />

      {records.map((item, index) => (
        <p key={index}>{item}</p>
      ))}
    </div>
  );
}

export default Progress;