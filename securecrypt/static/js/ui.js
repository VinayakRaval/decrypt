function openTab(tabName){

let tabs=document.querySelectorAll(".tab");

tabs.forEach(tab=>tab.classList.remove("active"));

document.getElementById(tabName).classList.add("active");

}

function checkPassword(){

let password=document.getElementById("password").value;

let strength="Weak";

if(password.length>8) strength="Medium";

if(password.match(/[A-Z]/) && password.match(/[0-9]/))
strength="Strong";

document.getElementById("strength").innerText="Strength: "+strength;

}