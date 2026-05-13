let upload = document.getElementById("upload");
let preview = document.getElementById("preview");
let button = document.getElementById("btn");
let result = document.getElementById("result");

upload.onchange = function(event) {
    let file = event.target.files[0];
    if (!file) return;

    preview.src = URL.createObjectURL(file);
};

button.onclick = async function() {

    let file = upload.files[0];

    if (!file) {
        alert("Please upload an image first!");
        return;
    }

    result.innerText = "Predicting... ⏳";

    let formData = new FormData();
    formData.append("image", file);

    try {
        let response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            body: formData
        });

        let data = await response.json();

        console.log("Response:", data);

        result.innerText =
            "Prediction: " + data.class_name +
            " | Confidence: " + data.confidence.toFixed(2);

    } catch (error) {
        console.error(error);
        result.innerText = "Error connecting to server";
    }
};