import { useState } from "react";
import { sendForm } from "../api";

export default function Register({onSuccess,onSwitch }) {
  const[username,setUsername]=useState("")
  const[email,setEmail]=useState("")
  const[password,setPassword]=useState("")
  const[picture,setPicture]=useState(null)
  const[message,setMessage]=useState("")
  const[dob,setDob]=useState("")
  const[confirmPassword,setConfirmPassword]=useState("")


  const register=async()=>{
    if (!username||!password||!picture||!dob){
      setMessage("Enter a username, password, picture and date of birth"); 
      return;
    }
    if(password!=confirmPassword){
      setMessage("Passwords dont match")
      return
    }

    const formData=new FormData()
    formData.append("username",username)
    formData.append("email",email)
    formData.append("password",password)
    formData.append("picture",picture)
    formData.append("dob",dob)

    const result=await sendForm("/register/",formData)

    if (result.includes("Registered successfully")){
      onSuccess()
    } 
    else{
      setMessage(result)
    }
  };

  return(
    <div className="page">
      <div className="box">
        <h2>Register</h2>

        <div className="field">
          <label for="username">Username</label>
          <input id="username" placeholder="Enter Username" 
            onChange={(e)=>setUsername(e.target.value)} />
        </div>
        
        <div className="field">
          <label for="email">Email</label>
          <input id="email" placeholder="Enter Email" 
            onChange={(e)=>setEmail(e.target.value)} />
        </div>
        
        <div className="field">
          <label for="password">Password</label>
          <input id="password" type="password" placeholder="Enter Password" 
            onChange={(e)=>setPassword(e.target.value)} />
        </div>

        <div className="field">
        <label for="confirm">Confirm password</label>
        <input id="confirm" type="password" placeholder="Re-type Password"
          onChange={(e) => setConfirmPassword(e.target.value)} />
        </div>

        <div className="field">
          <label for="dob">Date of Birth</label>
          <input id="dob" type="date"
          onChange={(e)=>setDob(e.target.value)}/>
        </div>
        
        <div className="field">
          <label for="picture">Profile Picture</label>
          <input id="picture" type="file" accept="image/*" 
          onChange={(e)=>setPicture(e.target.files[0])} />
        </div>
        
        <button onClick={register}>Register</button>

        <p className="switch-text">
          Already have an account?{" "}
        <span className="link" onClick={onSwitch}>Sign in</span>
        </p>
        <p>{message}</p>
      </div>
    </div>
  );
}