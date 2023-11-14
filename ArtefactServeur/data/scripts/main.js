let input = document.querySelector('#guess-zone');
let button = document.querySelector('#left');
let message = document.querySelector('h1');

button.addEventListener("click", function () {
    const psw = "jmdm";
    const usr = "usr"
    const ll = "8"
    const rl = "4"
    const url = "http://localhost:8080/action?password="+psw+"&user="+usr+"&llevel="+ll+"&rlevel="+rl;

    fetch(url, {
        method: "GET"
    })
    .then((response) => {
        if (response.ok) {
            // La requête a réussi
            alert("ok")
        } else {
            // La requête a échoué
            alert("echec")
        }
    })
    .catch((error) => {
        // Une erreur s'est produite
        alert("Erreur "+error)
    });
})
