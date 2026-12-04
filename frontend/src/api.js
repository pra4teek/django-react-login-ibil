import axios from "axios";

const api = axios.create({baseURL: "http://localhost:8000/api"});

api.interceptors.request.use((config)=>{
  const token = localStorage.getItem("access");
  if (token) 
    config.headers.Authorization = "Bearer "+token;
  return config;
});

export async function send(path,body){
  try{
    const res=await api.post(path,body);
    return JSON.stringify(res.data);
  } 
  catch(err){
    if (err.response) 
        return JSON.stringify(err.response.data);
    return "Error while connecting the server";
  }
}

export async function sendForm(path,formData){
  try{
    const res=await api.post(path,formData);
    return JSON.stringify(res.data);
  } 
  catch(err){
    if (err.response) 
        return JSON.stringify(err.response.data);
    return "Error while connecting the server";
  }
}

export async function getProfile(){
  try{
    const res=await api.get("/profile/");
    return res.data;
  } 
  catch{
    return null;
  }
}