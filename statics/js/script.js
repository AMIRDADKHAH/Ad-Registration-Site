function change_opacity(element_id) {
    var n = document.getElementById(element_id);
    if (n.style.opacity == "0") {
        n.style = "opacity: 1; pointer-events: auto;";
    }
    else {
        n.style = "opacity: 0; pointer-events: none;";
    }
}

function change_image(location_image) {
    document.getElementById("main-img").src = location_image;
}