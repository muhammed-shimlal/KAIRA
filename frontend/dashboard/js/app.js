document.addEventListener("DOMContentLoaded", () => {
    console.log("KAIRA TV Dashboard Initializing...");
    Avatar.setState("offline");

    // Connect to REAL Backend
    WSClient.connect(); 
});
