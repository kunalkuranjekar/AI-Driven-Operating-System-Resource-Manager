let labels = [];

let cpuNormal = [];
let memNormal = [];

let cpuAI = [];
let memAI = [];

// NORMAL chart
const ctxNormal = document.getElementById("chartNormal").getContext("2d");
const chartNormal = new Chart(ctxNormal, {
    type: "line",
    data: {
        labels: labels,
        datasets: [
            { label: "CPU", data: cpuNormal, borderWidth: 2 },
            { label: "Memory", data: memNormal, borderWidth: 2 }
        ]
    },
    options: {
        animation: false
    }
});

// AI chart
const ctxAI = document.getElementById("chartAI").getContext("2d");
const chartAI = new Chart(ctxAI, {
    type: "line",
    data: {
        labels: labels,
        datasets: [
            { label: "CPU", data: cpuAI, borderWidth: 2 },
            { label: "Memory", data: memAI, borderWidth: 2 }
        ]
    },
    options: {
        animation: false
    }
});

function fetchData() {
    fetch("/data")
        .then(res => res.json())
        .then(data => {

            // UNIQUE TIME LABEL (important fix 🔥)
            let timeLabel = new Date().toLocaleTimeString();

            // UI update
            document.getElementById("cpu_normal").innerText = data.cpu_normal.toFixed(1);
            document.getElementById("memory_normal").innerText = data.memory_normal.toFixed(1);

            document.getElementById("cpu_ai").innerText = data.cpu_ai.toFixed(1);
            document.getElementById("memory_ai").innerText = data.memory_ai.toFixed(1);

            document.getElementById("improvement_cpu").innerText = data.improvement_cpu.toFixed(1);
            document.getElementById("improvement_memory").innerText = data.improvement_memory.toFixed(1);

            // PUSH DATA
            labels.push(timeLabel);

            cpuNormal.push(data.cpu_normal);
            memNormal.push(data.memory_normal);

            cpuAI.push(data.cpu_ai);
            memAI.push(data.memory_ai);

            // LIMIT SIZE
            if (labels.length > 20) {
                labels.shift();
                cpuNormal.shift();
                memNormal.shift();
                cpuAI.shift();
                memAI.shift();
            }

            // FORCE UPDATE (important 🔥)
            chartNormal.data.labels = labels;
            chartAI.data.labels = labels;

            chartNormal.update('none');
            chartAI.update('none');
        });
}

setInterval(fetchData, 1000);