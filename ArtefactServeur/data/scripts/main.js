let button_z = document.querySelector("#button-z");
let button_q = document.querySelector("#button-q");
let button_s = document.querySelector("#button-s");
let button_d = document.querySelector("#button-d");


let input_psw = document.querySelector("#psw");

let s = document.querySelector("#status");
let auto = document.querySelector("#auto");


auto.addEventListener("change", function () {
    if(auto.checked) sendRequest("auto")
    else sendRequest("notauto")
});



button_z.addEventListener("click", function () {
    sendRequest("up");
});
button_q.addEventListener("click", function () {
    sendRequest("left");
});
button_s.addEventListener("click", function () {
    sendRequest("down");
});
button_d.addEventListener("click", function () {
    sendRequest("right");
});



document.addEventListener("keydown", function (event) {
    if (!event.repeat){
        if (event.code == 'KeyD') {
            button_d.classList.add("button-pressed");
            sendRequest("right");
        }

        if (event.code == 'KeyW') {
            button_z.classList.add("button-pressed");
            sendRequest("up");
        }

        if (event.code == 'KeyS') {
            button_s.classList.add("button-pressed");
            sendRequest("down");
        }

        if (event.code == 'KeyA') {
            button_q.classList.add("button-pressed");
            sendRequest("left");
        }

        if (event.code == 'KeyP') {
            sendRequest("stop")
        }
    }
});

document.addEventListener("keyup", function (event) {
    if (event.code == 'KeyD') {
        button_d.classList.remove("button-pressed");
        sendRequest("stop");
    }
    if (event.code == 'KeyW') {
        button_z.classList.remove("button-pressed");
        sendRequest("stop");
    }
    if (event.code == 'KeyS') {
        button_s.classList.remove("button-pressed");
        sendRequest("stop");
    }
    if (event.code == 'KeyA') {
        button_q.classList.remove("button-pressed");
        sendRequest("stop");
    }

});


function sendRequest(action) {
    const url = "http://robotpi-18.enst.fr:8080/action";
    const mdp = document.cookie.split('=')[1];

  
    fetch(url, {
        method: "POST",
        body: JSON.stringify({"password": mdp,"action": action})
    })
    .then((response) => {
        if (response.ok) {
            // La requête a réussi
            s.innerHTML = "Ok"
        } else {
            // La requête a échoué
            s.innerHTML = "Not Ok"
        }
    })
    .catch((error) => {
        // Une erreur s'est produite
        alert("Erreur "+error)
    });
  }