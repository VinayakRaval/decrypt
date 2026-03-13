const dropZone = document.getElementById("drop-zone");

dropZone.addEventListener("dragover", (e)=>{
e.preventDefault();
dropZone.style.background="green";
});

dropZone.addEventListener("drop",(e)=>{
e.preventDefault();
const file = e.dataTransfer.files[0];
document.getElementById("file-input").files = e.dataTransfer.files;
});