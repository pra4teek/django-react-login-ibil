import { useState,useEffect } from "react";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Welcome from "./pages/Welcome";
import "./App.css";
import { getProfile } from "./api";

export default function App(){
  const [showRegister,setShowRegister]=useState(false)
  const [user,setUser]=useState(null)
  const [notice,setNotice]=useState("")

  useEffect(()=>{
    getProfile().then((data)=>{
      if (data){
        setUser(data);
      }
      else{
        localStorage.removeItem("access")
        localStorage.removeItem("refresh")
      }
    });
  },[])

  const logout=()=>{
    localStorage.removeItem("access")
    localStorage.removeItem("refresh")
    setUser(null)
  }
  if (user){
    return <Welcome user={user} onLogout={logout}/>
  }

  if (showRegister){
    return(
      <Register
        onSwitch={()=>setShowRegister(false)}
        onSuccess={()=>{
          setNotice("Account created successfully!")
          setShowRegister(false)
        }}
      />
    );
  }

  return(
    <Login
      notice={notice}
      onLogin={setUser}
      onSwitch={()=>{
        setNotice("")
        setShowRegister(true)
      }}
    />
  );
}