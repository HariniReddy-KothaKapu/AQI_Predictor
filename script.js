const form = document.getElementById('aqiForm');

form.addEventListener('submit', async (e) => {
    e.preventDefault(); // prevent page refresh

    // Get numbers from form
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());

    // Send numbers to backend
    const response = await fetch('http://127.0.0.1:5000/predict', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });

    // Show predicted AQI
    const result = await response.json();
    document.getElementById('result').innerText = `Predicted AQI: ${result.predicted_aqi}`;
});
