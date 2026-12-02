export default function Welcome({user}) {
  const[year,month,day]=user.dob.split('-');
  return(
    <div className="page">
      <div className="box">
        <h2>Welcome {user.username}</h2>
        {user.picture && <img  
          src={user.picture}  
          style={{
            width:"120px",
            height:"120px",
            borderRadius:"50%",
            objectFit:"cover",
            alignSelf:"center",
            marginBottom:"10px"
          }} 
        />}
        <p style={{textAlign:"center"}}>Date Of Birth: {day}-{month}-{year}</p>
        <p style={{textAlign:"center"}}>Email: {user.email}</p>
      </div>
    </div>
  );
}