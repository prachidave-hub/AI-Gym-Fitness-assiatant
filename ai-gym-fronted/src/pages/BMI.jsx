import { useState } from "react";

function BMI() {
  const [height, setHeight] = useState("");
  const [weight, setWeight] = useState("");
  const [bmi, setBmi] = useState("");
  const [result, setResult] = useState("");

  const handleBMI = async (e) => {
    e.preventDefault();

    try {
      const response = await fetch("http://127.0.0.1:5000/api/bmi", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          height,
          weight,
        }),
      });

      const data = await response.json();

      if (data.success) {
        setBmi(data.bmi);
        setResult(data.result);
      }
    } catch (error) {
      alert("Server Connection Error");
      console.log(error);
    }
  };

  return (
    <div style={{ textAlign: "center", marginTop: "30px" }}>
      <h2>BMI Calculator</h2>

      <form onSubmit={handleBMI}>
        <input
          type="number"
          placeholder="Height (cm)"
          value={height}
          onChange={(e) => setHeight(e.target.value)}
        />
        <br /><br />

        <input
          type="number"
          placeholder="Weight (kg)"
          value={weight}
          onChange={(e) => setWeight(e.target.value)}
        />
        <br /><br />

        <button type="submit">Calculate BMI</button>
      </form>

      <br />

      {bmi && (
        <div>
          <h3>BMI: {bmi}</h3>
          <h3>Result: {result}</h3>
        </div>
      )}
    </div>
  );
}

export default BMI;