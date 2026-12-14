import { useState,useEffect } from "react";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Welcome from "./pages/Welcome";
import "./App.css";
import { getProfile,logoutRequest,refreshSession } from "./api";

export default function App(){
  const [showRegister,setShowRegister]=useState(false)
  const [user,setUser]=useState(null)
  const [notice,setNotice]=useState("")
  const [loading,setLoading]=useState(true)        

  useEffect(()=>{
    if (!localStorage.getItem("uid")){
      setLoading(false)
      return
    }

    getProfile()
      .then((data)=>{
        if (data){
          setUser(data);
        }
      })
      .finally(()=>setLoading(false));
  },[])

  useEffect(()=>{
    if (!user)
      return
    const timer=setInterval(async()=>{
      const ok=await refreshSession();
      if (!ok)
        setUser(null)
    },5*1000);
    return ()=>clearInterval(timer);
  },[user])

  const logout=async()=>{
    await logoutRequest();
    localStorage.removeItem("uid")
    setUser(null)
  }

  if (loading){
    return null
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