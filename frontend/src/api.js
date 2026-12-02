export async function send(path,body){
    try{
        const res=await fetch("http://localhost:8000/api" + path,{
            method:"POST",
            credentials:"include",
            headers:{"Content-Type":"application/json"},
            body:JSON.stringify(body),
        });
        return await res.text()
    }
    catch{
        return "Error while connecting the server"
    }
}

export async function sendForm(path,formData){
    try{
        const res=await fetch("http://localhost:8000/api"+path,{
        method:"POST",
        body:formData,
    });
    return await res.text();
    }catch{
        return "Error while connecting to the server"
    }
    
    
}