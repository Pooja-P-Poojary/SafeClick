import { useState } from 'react'

function App(){
  const[message,setMessage]=useState("");
  const[result, setResult]=useState(null);

  async function checkMessage() {
    const response = await fetch("http://127.0.0.1:8000/analyze?message=" + encodeURIComponent(message));
    const data = await response.json();
    setResult(data) 
  }

  return(
    <div>
      <textarea value ={message} onChange={(e)=>setMessage(e.target.value)}/>
      <button onClick={checkMessage}>Check Message</button>
      {result&& (
        <div>
          <h2>Risk:{result.risk}</h2>
          <ul>
            {result.reasons.map((reasons)=>(
              <li key={reasons}>{reasons}</li>
            ))}
          </ul>
          </div>
      )}
    </div>
  );
}
export default App;