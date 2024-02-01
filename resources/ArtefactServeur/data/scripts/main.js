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
let time_between_two_requests = 200;
let last_request_start_time = (new Date()).getTime();

let key_pressed_counter = 0;

let moving = false;
let out_of_bounds = true;

auto.addEventListener("change", function () {
    if(auto.checked) sendRequest("auto");
    else sendRequest("notauto");
});

document.addEventListener("keydown", function (event) {
    if (!event.repeat){
        if (event.code == 'KeyD') {
            button_d.classList.add("button-pressed");
            key_pressed_counter++;
            sendRequest("right");
        }

        if (event.code == 'KeyW') {
            button_z.classList.add("button-pressed");
            sendRequest("up");
            key_pressed_counter++;

        }

        if (event.code == 'KeyS') {
            button_s.classList.add("button-pressed");
            sendRequest("down");
            key_pressed_counter++;

        }

        if (event.code == 'KeyA') {
            button_q.classList.add("button-pressed");
            sendRequest("left");
            key_pressed_counter++;

        }

        if (event.code == 'KeyP') {
            sendRequest("stop");
            key_pressed_counter++;

        }
    }
});

function everyButtonReleased() {
    return key_pressed_counter === 0;
}

document.addEventListener("keyup", function (event) {
    if (event.code == 'KeyD') {
        button_d.classList.remove("button-pressed");
        key_pressed_counter--;
        sendRequest("stop");
    }
    if (event.code == 'KeyW') {
        key_pressed_counter--;
        button_z.classList.remove("button-pressed");
        sendRequest("stop");
    }
    if (event.code == 'KeyS') {
        key_pressed_counter--;
        button_s.classList.remove("button-pressed");
        sendRequest("stop");
    }
    if (event.code == 'KeyA') {
        key_pressed_counter--;
        button_q.classList.remove("button-pressed");
        sendRequest("stop");
    }

});


cursor_container.addEventListener("mousedown", function (event) {
    moving = true;
});

document.addEventListener("mouseup", function (event) {
    moving = false;

    // Centrage
    cursor.style.top =  String(cursor_container.offsetTop + cursor_container.clientWidth/2 - cursor.clientWidth/2) + "px";
    cursor.style.left = String(cursor_container.offsetLeft + cursor_container.clientHeight/2 - cursor.clientWidth/2) + "px";

    sendRequest("stop");

});

cursor_container.addEventListener("mousemove", function (event) {

    if (moving) {


        if(!out_of_bounds) {
            let turn = 0;
            let forw = 0;

            cursor.style.top =  String(cursor_container.offsetTop + event.offsetY - cursor.clientWidth/2) + "px";
            cursor.style.left = String(cursor_container.offsetLeft + event.offsetX - cursor.clientWidth/2) + "px";

            forw = 100*2* ((cursor_container.clientWidth/2 - event.offsetY) / cursor_container.clientWidth);

            turn = 100*2* ((cursor_container.clientWidth/2 - event.offsetX) / cursor_container.clientWidth);
        
            console.log(forw + " " + -turn);

            sendRequest("custom", forw, -turn);
        }
        
    }
});

document.addEventListener("mousemove", (event) => {
    
    

    if(moving) {
        let rayon_max_carre = (cursor_container.clientWidth*cursor_container.clientWidth)/4;
        let x_rel = event.clientX - (cursor_container.offsetLeft + cursor_container.clientWidth/2);
        let y_rel = event.clientY - (cursor_container.offsetTop + cursor_container.clientHeight/2);
        let rayon_carre = x_rel*x_rel + y_rel*y_rel;

        if(rayon_carre > rayon_max_carre) {
            out_of_bounds = true;

            if(x_rel === 0) x_rel = 0.001;

            let angle = Math.atan(y_rel/x_rel);
            let rayon = Math.sqrt(rayon_carre);

            let forw = 100*Math.sin(angle);
            let turn = 100*Math.cos(angle);

            sendRequest("custom", forw, -turn);

        } else {
            out_of_bounds = false;
        }
        
        
    }

    if(out_of_bounds && moving) {

        let x_rel = event.clientX - (cursor_container.offsetLeft + cursor_container.clientWidth/2);
        let y_rel = event.clientY - (cursor_container.offsetTop + cursor_container.clientHeight/2);

        if(x_rel === 0) x_rel = 0.001;

        let angle = Math.atan(y_rel/x_rel);
        let signe = Math.sign(x_rel);

        let rayon_max_carre = (cursor_container.clientWidth*cursor_container.clientWidth)/4;


        cursor.style.top =  String(cursor_container.offsetTop + cursor_container.clientWidth/2 + signe*(Math.sqrt(rayon_max_carre) - cursor.clientWidth/2)*Math.sin(angle)) + "px";
        cursor.style.left = String(cursor_container.offsetLeft + cursor_container.clientWidth/2 + signe*(Math.sqrt(rayon_max_carre) - cursor.clientWidth/2)*Math.cos(angle)) + "px";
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

function sendRequest(action, forw = 0, turn = 0) {

    let time = (new Date()).getTime();

    if(time - last_request_start_time < time_between_two_requests) {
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
        signal: AbortSignal.timeout(500)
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