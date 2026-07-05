const ear = document.getElementById("ear")
const mar = document.getElementById("mar")
const head = document.getElementById("head")
const status = document.getElementById("status")

const alarm = document.getElementById("alarm")

async function updateStatus(){

    const res = await fetch("/status")

    const data = await res.json()

    ear.innerText = data.ear
    mar.innerText = data.mar
    head.innerText = data.head_tilt + "°"

    if(data.drowsy){

        status.innerText="DROWSY ⚠️"
        status.style.color="red"
        alarm.play()

    }else{

        status.innerText="Normal"
        status.style.color="lightgreen"
        alarm.pause()

    }

}

setInterval(updateStatus,1000)