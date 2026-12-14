import axios from "axios";

const api=axios.create({
  baseURL:"http://localhost:8000/api",
  withCredentials:true,              
});


api.interceptors.request.use((config)=>{
  const uid=localStorage.getItem("uid");
  if (uid) 
    config.headers.Authorization = "Bearer " + uid;
  return config;
});

export async function refreshSession(){
  const uid=localStorage.getItem("uid");
  if (!uid)
    return false;
  try{
    await axios.post("http://localhost:8000/api/auth/refresh/", { uid });
    return true;
  } 
  catch{
    localStorage.removeItem("uid");       
    return false;
  }
}

api.interceptors.response.use((response)=>response,
  async (error)=>{
    const failed=error.config;
    const isAuthCall=failed.url.includes("/login/")||failed.url.includes("/auth/");

    if (error.response?.status ===401&& !failed.retried && !isAuthCall) {
      failed.retried=true;
      if (await refreshSession()){
        return api(failed);
      }
    }
    return Promise.reject(error);
  }
);

export async function send(path, body){
  try{
    const res=await api.post(path, body);
    return JSON.stringify(res.data);
  } catch(err){
    if (err.response) 
      return JSON.stringify(err.response.data);
    return "Error while connecting the server";
  }
}

export async function sendForm(path, formData){
  try{
    const res=await api.post(path,formData);
    return JSON.stringify(res.data);
  }catch (err){
    if (err.response) 
      return JSON.stringify(err.response.data);
    return "Error while connecting the server";
  }
}

export async function getProfile(){
  try{
    const res=await api.get("/profile/");
    return res.data;
  }catch{
    return null;
  }
}

export async function logoutRequest(){
  try{
    await api.post("/auth/logout/", {uid: localStorage.getItem("uid") });
  }catch (err){
    console.log("Logout failed:", err);
  }
}