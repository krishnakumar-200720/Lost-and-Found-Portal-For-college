function searchItems() {

    let input = document.getElementById("searchBox");

    let searchText = input.value.toLowerCase();

    let cards = document.querySelectorAll(".item-card");

    cards.forEach(function(card) {

        let text = card.innerText.toLowerCase();

        if (text.includes(searchText)) {

            card.style.display = "block";

        } else {

            card.style.display = "none";

        }

    });

}