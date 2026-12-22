// --- static/js/dashboard.js ---

document.addEventListener('DOMContentLoaded', () => {
    
    const chartCanvas = document.getElementById('mainDashboardChart');
    
    if (chartCanvas) {
        const ctx = chartCanvas.getContext('2d');
        
        // Global Chart Styling for SaaS look
        Chart.defaults.font.family = "'Inter', sans-serif";
        Chart.defaults.color = '#6B7280';
        Chart.defaults.scale.grid.color = '#F3F4F6';

        // Gradient for Solar Generation
        const gradientGreen = ctx.createLinearGradient(0, 0, 0, 400);
        gradientGreen.addColorStop(0, 'rgba(46, 204, 113, 0.4)'); // Eco Green transparent
        gradientGreen.addColorStop(1, 'rgba(46, 204, 113, 0.0)');

        // Retrieve dynamic data from Flask (passed via window.chartData in the HTML)
        // Fallback to default arrays if the dynamic data is not found
        const chartLabels = window.chartData ? window.chartData.labels : ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
        const generationData = window.chartData ? window.chartData.generation : [22, 28, 25, 30, 24, 32, 28.4];
        const consumptionData = window.chartData ? window.chartData.consumption : [12, 10, 14, 8, 11, 6, 4.2];

        new Chart(ctx, {
            type: 'line',
            data: {
                labels: chartLabels,
                datasets: [
                    {
                        label: 'Solar Generation (kWh)',
                        data: generationData,
                        borderColor: '#2ECC71', // Eco Green
                        backgroundColor: gradientGreen,
                        borderWidth: 3,
                        pointBackgroundColor: '#ffffff',
                        pointBorderColor: '#2ECC71',
                        pointBorderWidth: 2,
                        pointRadius: 4,
                        pointHoverRadius: 6,
                        tension: 0.4, // Smooth curves
                        fill: true
                    },
                    {
                        label: 'Grid Consumption (kWh)',
                        data: consumptionData,
                        borderColor: '#2563EB', // Energy Blue
                        borderWidth: 3,
                        borderDash: [5, 5], // Dashed line to indicate external pull
                        pointBackgroundColor: '#ffffff',
                        pointBorderColor: '#2563EB',
                        pointBorderWidth: 2,
                        pointRadius: 4,
                        pointHoverRadius: 6,
                        tension: 0.4
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'top',
                        align: 'end',
                        labels: {
                            usePointStyle: true,
                            boxWidth: 8,
                            padding: 20
                        }
                    },
                    tooltip: {
                        backgroundColor: '#374151',
                        titleFont: { size: 13 },
                        bodyFont: { size: 13 },
                        padding: 12,
                        cornerRadius: 8,
                        displayColors: true,
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        border: { display: false },
                        title: {
                            display: true,
                            text: 'Energy (kWh)',
                            font: { size: 12, weight: '500' }
                        }
                    },
                    x: {
                        grid: { display: false },
                        border: { display: false }
                    }
                },
                interaction: {
                    mode: 'index',
                    intersect: false,
                }
            }
        });
    } else {
        console.error("Dashboard chart canvas not found.");
    }
});