function copyText(){

let text = document.getElementById("resultText").innerText;

navigator.clipboard.writeText(text);

alert("Result copied to clipboard");

}