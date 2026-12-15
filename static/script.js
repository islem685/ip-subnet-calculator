
const button = document.getElementById("calculateBtn");

button.addEventListener("click", async function() {

    const ip = document.getElementById("ip").value;

    const results = document.getElementById("results");

    try {

        const response = await fetch("/calculate", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                ip: ip
            })

        });

        const data = await response.json();

        if (!response.ok) {
            results.innerHTML = data.error;
            return;
        }

        results.innerHTML = `
            <h2>Network Information</h2>

            <p>Network Address: ${data.network}</p>

            <p>Subnet Mask: ${data.netmask}</p>

            <p>Broadcast: ${data.broadcast}</p>

            <p>First Usable IP: ${data.first_ip}</p>

            <p>Last Usable IP: ${data.last_ip}</p>

            <p>Total Addresses: ${data.total_addresses}</p>

            <p>Usable Addresses: ${data.usable_addresses}</p>
        `;

    } catch (error) {

        results.innerHTML = "Server connection error.";

    }

});
