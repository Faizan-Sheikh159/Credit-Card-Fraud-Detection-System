const chartTextColor = "#cbd5e1";
const gridColor = "rgba(148, 163, 184, 0.12)";

const classChartData = window.classChartData;
const amountChartData = window.amountChartData;
const riskChartData = window.riskChartData;

new Chart(document.getElementById("classChart"), {
    type: "doughnut",
    data: {
        labels: classChartData.labels,
        datasets: [{
            data: classChartData.values,
            backgroundColor: [
                "rgba(34, 197, 94, 0.85)",
                "rgba(239, 68, 68, 0.9)"
            ],
            borderColor: [
                "rgba(34, 197, 94, 1)",
                "rgba(239, 68, 68, 1)"
            ],
            borderWidth: 2
        }]
    },
    options: {
        responsive: true,
        plugins: {
            legend: {
                labels: {
                    color: chartTextColor
                }
            }
        }
    }
});

new Chart(document.getElementById("amountChart"), {
    type: "bar",
    data: {
        labels: ["Normal Avg Amount", "Fraud Avg Amount"],
        datasets: [{
            label: "Average Transaction Amount",
            data: [
                amountChartData.normal_avg,
                amountChartData.fraud_avg
            ],
            backgroundColor: [
                "rgba(56, 189, 248, 0.75)",
                "rgba(248, 113, 113, 0.85)"
            ],
            borderRadius: 14
        }]
    },
    options: {
        responsive: true,
        scales: {
            x: {
                ticks: {
                    color: chartTextColor
                },
                grid: {
                    color: gridColor
                }
            },
            y: {
                ticks: {
                    color: chartTextColor
                },
                grid: {
                    color: gridColor
                }
            }
        },
        plugins: {
            legend: {
                labels: {
                    color: chartTextColor
                }
            }
        }
    }
});

new Chart(document.getElementById("riskChart"), {
    type: "bar",
    data: {
        labels: ["Low Value", "Medium Value", "High Value"],
        datasets: [{
            label: "Transaction Count",
            data: [
                riskChartData.low,
                riskChartData.medium,
                riskChartData.high
            ],
            backgroundColor: [
                "rgba(34, 197, 94, 0.75)",
                "rgba(250, 204, 21, 0.8)",
                "rgba(239, 68, 68, 0.85)"
            ],
            borderRadius: 14
        }]
    },
    options: {
        responsive: true,
        scales: {
            x: {
                ticks: {
                    color: chartTextColor
                },
                grid: {
                    color: gridColor
                }
            },
            y: {
                ticks: {
                    color: chartTextColor
                },
                grid: {
                    color: gridColor
                }
            }
        },
        plugins: {
            legend: {
                labels: {
                    color: chartTextColor
                }
            }
        }
    }
});