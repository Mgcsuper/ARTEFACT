let button_z = document.querySelector("#button-z");
let button_q = document.querySelector("#button-q");
let button_s = document.querySelector("#button-s");
let button_d = document.querySelector("#button-d");


let input_psw = document.querySelector("#psw");

let s = document.querySelector("#status");
let auto = document.querySelector("#auto");


let cursor = document.querySelector(".cursor");
let cursor_container = document.querySelector(".directional-container");
let cursor_container_container = document.querySelector(".directional-container-container");
let time_between_two_requests = 300;
let last_request_start_time = (new Date()).getTime();

let key_pressed_counter = 0;

let moving = false;
let out_of_bounds = true;

let forw_button = 0;
let turn_button = 0;

let speed = 80
let turn_speed = 30


let speed_indicator = document.querySelector("#speed-indicator");
let speed_setter = document.querySelector("#volume");

function changeSpeed(new_speed) {
    speed_indicator.innerHTML = new_speed;
    speed = new_speed;
}

auto.addEventListener("change", function () {
    if(auto.checked) sendRequest("auto");
    else sendRequest("notauto");
});

document.addEventListener("keydown", function (event) {
    if (!event.repeat){
        if (event.code == 'KeyD') {
            button_d.classList.add("button-pressed");
            turn_button = turn_speed
            sendRequest("custom", forw_button, turn_button);
            
        }

        if (event.code == 'KeyW') {
            button_z.classList.add("button-pressed");
            forw_button = speed
            sendRequest("custom", forw_button, turn_button);
            
        }

        if (event.code == 'KeyS') {
            button_s.classList.add("button-pressed");
            forw_button = -speed
            sendRequest("custom", forw_button, turn_button);
            
        }

        if (event.code == 'KeyA') {
            button_q.classList.add("button-pressed");
            turn_button = -turn_speed
            sendRequest("custom", forw_button, turn_button);
            
        }

        if (event.code == 'KeyP') {
            sendRequest("stop");
            forw_button = 0
            turn_button = 0
        }
    }
});

speed_setter.addEventListener("change", (event) => {
    changeSpeed(speed_setter.value);
});

function everyButtonReleased() {
    return key_pressed_counter === 0;
}

document.addEventListener("keyup", function (event) {
    if (event.code == 'KeyD') {
        button_d.classList.remove("button-pressed");
        turn_button = 0
        sendRequest("custom", forw_button, turn_button);

    }

    if (event.code == 'KeyW') {
        button_z.classList.remove("button-pressed");
        forw_button = 0
        sendRequest("custom", forw_button, turn_button);

    }

    if (event.code == 'KeyS') {
        button_s.classList.remove("button-pressed");
        forw_button = 0
        sendRequest("custom", forw_button, turn_button);

    }

    if (event.code == 'KeyA') {
        button_q.classList.remove("button-pressed");
        turn_button = 0
        sendRequest("custom", forw_button, turn_button);
    }
});

function parseCookies(cookieString) {
    var cookies = {};
    if (cookieString) {
        var cookieArray = cookieString.split(';');
        for (var i = 0; i < cookieArray.length; i++) {
            var cookie = cookieArray[i].trim();
            var separatorIndex = cookie.indexOf('=');
            var cookieName = cookie.substring(0, separatorIndex);
            var cookieValue = cookie.substring(separatorIndex + 1);
            cookies[cookieName] = cookieValue;
        }
    }
    return cookies;
}

function sendRequest(action, forw = 0, turn = 0, priority=1) {

    let time = (new Date()).getTime();

    if(time - last_request_start_time < time_between_two_requests && priority === 0) {
        return;
    }

    last_request_start_time = time;


    const url = "http://robotpi-18.enst.fr:8080/action";
    let cookies = document.cookie;
    let cookies_parsed = parseCookies(cookies);
    let mdp = "";

    if(cookies_parsed["mdp"] != undefined) {
        mdp = cookies_parsed["mdp"];
    }
    

    s.innerHTML = "Envoie d'une requête...";
    fetch(url, {
        method: "POST",
        body: JSON.stringify({"password": mdp,"action": action, "forw": forw, "turn": turn}),
        signal: AbortSignal.timeout(700)
    })
    .then((response) => {
        if (response.ok) {
            // La requête a réussi
            s.innerHTML = "Ok";
        } else {
            // La requête a échoué
            s.innerHTML = "Not Ok";
        }
    })
    .catch((error) => {
        // Une erreur s'est produite
        s.innerHTML = "Non envoyé "+error;
    });
}