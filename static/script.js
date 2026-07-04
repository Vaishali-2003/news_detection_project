function validateForm() {
    let text = document.getElementById("news").value;

    if (text.trim() === "") {
        alert("⚠️ Please enter news text!");
        return false;
    }
    return true;
}

function showLoading() {
    document.getElementById("loading").classList.remove("hidden");
}

function clearText() {
    document.getElementById("news").value = "";
}

window.onload = function () {
    let resultBox = document.getElementById("result");

    if (resultBox) {
        let text = resultBox.innerText.toLowerCase();

        if (text.includes("real")) {
            resultBox.style.background = "#d4edda";
            resultBox.style.color = "green";
        } else if (text.includes("fake")) {
            resultBox.style.background = "#f8d7da";
            resultBox.style.color = "red";
        }
    }
};