function verif(){
    //email
    E=document.getElementById("email").value;
    if(E.length<=5 || E.indexOf("@")==-1){
        alert("Email invalide");
        return false;
    }
}