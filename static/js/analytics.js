// --- static/js/analytics.js ---
document.addEventListener('DOMContentLoaded', () => {
    // Detailed Net Metering Chart (Mixed Chart)
    const analyticsCtx = document.getElementById('detailedAnalyticsChart');
    if (analyticsCtx) {
        new Chart(analyticsCtx.getContext('2d'), {
            type: 'bar',
            data: {
                labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                datasets: [
                    {
                        type: 'line',
                        label: 'Net Balance (kWh)',
                        data: [10, 18, 11, 21, 13, 26, 24],
                        borderColor: '#FFC107', // Solar Yellow
                        borderWidth: 3,
                        tension: 0.3,
                        fill: false
                    },
                    {
                        label: 'Energy Exported',
                        data: [5, 8, 4, 9, 6, 12, 10],
                        backgroundColor: '#2ECC71', // Eco Green
                        borderRadius: 4
                    },
                    {
                        label: 'Self-Consumption',
                        data: [17, 20, 21, 21, 18, 20, 18.4],
                        backgroundColor: '#2563EB', // Energy Blue
                        borderRadius: 4
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: {
                    x: { stacked: true, grid: { display: false } },
                    y: { stacked: true, beginAtZero: true, grid: { color: '#F3F4F6' } }
                },
                plugins: {
                    legend: { position: 'top', labels: { usePointStyle: true } }
                }
            }
        });
    }

    // Distribution Doughnut Chart
    const distCtx = document.getElementById('distributionChart');
    if (distCtx) {
        new Chart(distCtx.getContext('2d'), {
            type: 'doughnut',
            data: {
                labels: ['Exported to Grid', 'Home Usage (Solar)', 'Grid Pull'],
                datasets: [{
                    data: [35, 50, 15],
                    backgroundColor: ['#2ECC71', '#FFC107', '#2563EB'],
                    borderWidth: 0,
                    hoverOffset: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                cutout: '75%',
                plugins: {
                    legend: { position: 'right', labels: { usePointStyle: true } }
                }
            }
        });
    }
});