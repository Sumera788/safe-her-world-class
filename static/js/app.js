document.addEventListener("DOMContentLoaded",()=>{
 const menu=document.getElementById("mobileMenu"), links=document.getElementById("navlinks");
 if(menu&&links)menu.addEventListener("click",()=>links.classList.toggle("open"));
 const toggle=document.getElementById("themeToggle");
 if(toggle){if(localStorage.getItem("safeher-theme")==="dark")document.body.classList.add("dark");toggle.addEventListener("click",()=>{document.body.classList.toggle("dark");localStorage.setItem("safeher-theme",document.body.classList.contains("dark")?"dark":"light");});}
 const locBtn=document.getElementById("locBtn");
 if(locBtn)locBtn.addEventListener("click",()=>{const s=document.getElementById("locStatus");if(!navigator.geolocation){s.textContent="Geolocation is not supported.";return;}s.textContent="Requesting location permission…";navigator.geolocation.getCurrentPosition(p=>{document.getElementById("id_latitude").value=p.coords.latitude.toFixed(7);document.getElementById("id_longitude").value=p.coords.longitude.toFixed(7);s.textContent="Location added for this alert. It will be saved only when you submit.";},()=>s.textContent="Could not access location. You can submit without it.",{enableHighAccuracy:true,timeout:10000});});
 const answer=document.getElementById("answerCall"),decline=document.getElementById("declineCall"),state=document.getElementById("callState");
 if(answer&&state)answer.onclick=()=>state.textContent="Demo call answered — no real call was placed.";
 if(decline&&state)decline.onclick=()=>state.textContent="Demo call declined.";
});
