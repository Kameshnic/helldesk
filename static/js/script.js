// Help Desk Ticketing System

console.log("Help Desk Ticketing System Loaded");

// Auto-hide flash messages after 3 seconds
setTimeout(() => {
    const flash = document.querySelector(".flash-message");

    if (flash) {
        flash.style.display = "none";
    }
}, 3000);

// Confirm before deleting a ticket
document.addEventListener("click", function (event) {
    if (event.target.innerText === "Delete") {
        if (!confirm("Are you sure you want to delete this ticket?")) {
            event.preventDefault();
        }
    }
});