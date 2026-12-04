import { useState } from "react";
import { send } from "../api";

export default function Login({onLogin,onSwitch,notice}) {
  const [username,setUsername]=useState("")
  const [password,setPassword]=useState("")
  const [message,setMessage]=useState("")

  

  const login=async()=>{
    if (!username||!password){
      setMessage("Enter a username and password")
      return;
    }

    const result=await send("/login/",{username,password});
    
    const data=JSON.parse(result)
    localStorage.setItem("access",data.access)
    localStorage.setItem("refresh",data.refresh)
    onLogin(data)

    if (result.includes("Logged In")){
      onLogin(JSON.parse(result))
    } 
    else if (result.includes("Error while connecting")){
      setMessage("Cannot reach the server!")
    } 
    else{
      setMessage("Invalid credentials")
    }
  };

  

  return(
    <div className="page">
      <div className="box">
        <h2>Login</h2>

        <div className="field">
          <label for="username">Enter Username</label>
            <input id="username" placeholder="Username" 
              onChange={(e)=>setUsername(e.target.value)} />
        </div>
        
        <div className="field">
          <label for="password">Enter Password</label>
          <input id= "password" type="password" placeholder="Password" 
            onChange={(e)=>setPassword(e.target.value)} />
        </div>
        
        <div className="buttons">
          <button onClick={login}>Login</button>
        </div>
        <p className="switch-text">
          New user?{" "}
            <span className="link" onClick={onSwitch}>Register</span>
        </p>
        <p>{message||notice}</p>
      </div>
    </div>
  );
}