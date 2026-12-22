// --- static/js/main.js ---

document.addEventListener('DOMContentLoaded', () => {
    // 1. Initialize any global tooltips or dropdowns here
    console.log("SmartSolar Platform initialized.");

    // 2. Dark Mode Toggle Logic (Placeholder for future implementation)
    const darkModeToggle = document.getElementById('dark-mode-toggle');
    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', () => {
            document.body.classList.toggle('dark-theme');
            // Save preference to localStorage
            const isDark = document.body.classList.contains('dark-theme');
            localStorage.setItem('theme', isDark ? 'dark' : 'light');
        });
    }

    // 3. Load saved theme
    if (localStorage.getItem('theme') === 'dark') {
        document.body.classList.add('dark-theme');
    }
});