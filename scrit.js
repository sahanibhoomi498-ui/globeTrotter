const API = "http://127.0.0.1:5000";

document.addEventListener("DOMContentLoaded", () => {

    // HERO BUTTONS
    document.getElementById("exploreBtn")?.addEventListener("click", () => {
        document.getElementById("discover")?.scrollIntoView({
            behavior: "smooth"
        });
    });

    document.getElementById("planTripBtn")?.addEventListener("click", () => {
        document.getElementById("trips")?.scrollIntoView({
            behavior: "smooth"
        });
    });

    // LOGIN
    document.getElementById("loginBtn")?.addEventListener("click", () => {
        const email = prompt("Enter your email:");
        if (!email) return;

        const password = prompt("Enter your password:");
        if (!password) return;

        alert("✅ Login successful!\n\nWelcome to GlobeTrotter!");
    });

    // SIGNUP
    document.getElementById("signupBtn")?.addEventListener("click", () => {
        const name = prompt("Enter your name:");
        if (!name) return;

        const email = prompt("Enter your email:");
        if (!email) return;

        alert("🎉 Account created successfully!\n\nWelcome, " + name + "!");
    });

    // NAVIGATION
    document.querySelectorAll(".nav-links a").forEach(link => {
        link.addEventListener("click", event => {
            const target = document.querySelector(link.getAttribute("href"));

            if (target) {
                event.preventDefault();
                target.scrollIntoView({
                    behavior: "smooth"
                });
            }
        });
    });

    // TRAVEL MODES
    document.querySelectorAll(".travel-mode").forEach(mode => {
        mode.addEventListener("click", () => {

            document.querySelectorAll(".travel-mode")
                .forEach(item => item.classList.remove("active"));

            mode.classList.add("active");

            alert("🚗 Travel mode selected: " + mode.dataset.mode);
        });
    });

    // FEATURE BUTTONS
    document.querySelectorAll(".feature-link").forEach(button => {
        button.addEventListener("click", () => {

            const text = button.textContent
                .replace("→", "")
                .trim();

            if (text.includes("Create itinerary")) {
                alert("✈️ Trip Planner\n\nYour itinerary planner is ready!");
            }

            else if (text.includes("Explore destinations")) {
                document.getElementById("discover")?.scrollIntoView({
                    behavior: "smooth"
                });
            }

            else if (text.includes("View budget")) {
                alert("💰 Budget Manager\n\nBudget tracking is ready!");
            }

            else if (text.includes("Share trip")) {
                alert("🔗 Share Journey\n\nYour trip can now be shared!");
            }
        });
    });

    // NAVBAR EFFECT
    const navbar = document.querySelector(".navbar");

    window.addEventListener("scroll", () => {
        if (window.scrollY > 30) {
            navbar?.classList.add("navbar-scrolled");
        } else {
            navbar?.classList.remove("navbar-scrolled");
        }
    });

    // BACKEND TEST
    fetch(`${API}/api/health`)
        .then(response => {
            if (!response.ok) throw new Error("Backend not responding");
            return response.json();
        })
        .then(data => {
            console.log("✅ Backend connected:", data);
        })
        .catch(() => {
            console.log("⚠️ Backend unavailable — frontend demo mode active.");
        });

    console.log("🌍 GlobeTrotter loaded successfully!");
});