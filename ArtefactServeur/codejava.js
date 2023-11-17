// Event Listener

        var buttonClick = document.getElementById('btnContainer').addEventListener('click', function(event) {

          if (event.target.nodeName == "BUTTON") {

            var tar = event.target.id;

            console.log(tar);

            $.getJSON('/'+tar,

                function(data) {

              //do nothing

            });

            return false;

          }

        });


function sendRequest(action) {
  const url = "http://localhost:8080/action?action="+action;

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
}