async function checkClaim() {
    let weather = document.getElementById("weather").value;
    let temperature = document.getElementById("temperature").value;
    let aqi = document.getElementById("aqi").value;
    let movement = document.getElementById("movement").value;

    let result = document.getElementById("result");

    let response = await fetch("http://127.0.0.1:5000/check-claim", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            weather: weather,
            temperature: parseInt(temperature),
            aqi: parseInt(aqi),
            movement_score: parseInt(movement),
            location_pattern: "normal"
        })
    });

    let data = await response.json();

    result.innerHTML = data.message;
    result.style.color = data.status === "approved" ? "green" : "red";
}