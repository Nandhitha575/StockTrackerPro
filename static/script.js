async function fetchStockPrice(symbol) {
    try {
        const response = await fetch(/get_price?symbol=${symbol});
        const data = await response.json();

        if (data.error) {
            alert("Error: " + data.error);
        } else {
            document.getElementById("price-display").innerText =
                ${data.symbol}: $${data.price};
        }
    } catch (err) {
        console.error("Error fetching stock price:", err);
    }
}

// Example: when user clicks Search
document.getElementById("search-btn").addEventListener("click", () => {
    const symbol = document.getElementById("search-input").value;
    fetchStockPrice(symbol);
});
    fetch(/get_price?symbol=${symbol})
        .then(response => response.json())
        .then(data => {
            document.getElementById("price-display").textContent =
                Price: ${data.price};
        })
        .catch(error => {
            document.getElementById("price-display").textContent =
                "Error fetching data!";
            console.error(error);
        });