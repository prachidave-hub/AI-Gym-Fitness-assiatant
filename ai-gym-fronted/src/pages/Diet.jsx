import { useState } from "react"; 
function Diet() { 
    const [goal, setGoal] = useState(""); 
    const [diet, setDiet] = useState([]); 
    const handleDiet = async (e) => { e.preventDefault(); 
        try { 
            const response = await fetch("http://127.0.0.1:5000/api/diet", 
                { 
                    method: "POST", 
                    headers: { "Content-Type": "application/json",

                     }, 
                     body: JSON.stringify({ goal }), 
                    }); 
        const data = await response.json(); 
        if (data.success) { setDiet(data.diet); } 
    } catch (error) { alert("Server Connection Error"); console.log(error); 

    } 
}; 
        return ( <div style={{ textAlign: "center", marginTop: "30px" }}>
             <h2>Diet Planner</h2> 
             <form onSubmit={handleDiet}> 
                <select value={goal} onChange={(e) => setGoal(e.target.value)} > 
                    <option value="">Select Goal</option> 
                    <option value="weight_loss">Weight Loss</option> 
                    <option value="weight_gain">Weight Gain</option> 
                    <option value="muscle_gain">Muscle Gain</option>
                     </select> 
                     <br /><br /> 
                     <button type="submit">Get Diet Plan</button>
                      </form>
                       <br /> {diet.map((item, index) => ( <p key={index}>{item}</p> ))} </div> ); } 
                       export default Diet;