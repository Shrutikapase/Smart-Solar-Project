// --- static/js/gamification.js ---
document.addEventListener('DOMContentLoaded', () => {
    // Animate the progress bar on load for satisfying UX
    const progressFill = document.getElementById('levelProgress');
    
    if (progressFill) {
        const targetWidth = progressFill.getAttribute('data-target');
        
        // Slight delay for visual impact
        setTimeout(() => {
            progressFill.style.width = targetWidth;
        }, 300);
    }
});
