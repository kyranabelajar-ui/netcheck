const startButton = document.getElementById("startTest");
const statusText = document.getElementById("status");

const downloadText = document.getElementById("download");
const uploadText = document.getElementById("upload");
const pingText = document.getElementById("ping");
const jitterText = document.getElementById("jitter");


// Mengukur waktu respons server
async function measurePing() {
    const results = [];

    for (let i = 0; i < 5; i++) {
        const start = performance.now();

        const response = await fetch(
            `/api/ping?t=${Date.now()}-${i}`,
            { cache: "no-store" }
        );

        if (!response.ok) {
            throw new Error("Pengukuran ping gagal");
        }

        const end = performance.now();
        results.push(end - start);
    }

    const averagePing =
        results.reduce((a, b) => a + b, 0) / results.length;

    const differences = [];

    for (let i = 1; i < results.length; i++) {
        differences.push(Math.abs(results[i] - results[i - 1]));
    }

    const jitter =
        differences.reduce((a, b) => a + b, 0) / differences.length;

    return {
        ping: averagePing,
        jitter: jitter
    };
}


// Mengukur kecepatan download
async function measureDownload() {
    const start = performance.now();

    const response = await fetch(
        `/api/download?size=5&t=${Date.now()}`,
        { cache: "no-store" }
    );

    if (!response.ok) {
        throw new Error("Download gagal");
    }

    const data = await response.arrayBuffer();
    const end = performance.now();

    const duration = (end - start) / 1000;
    const speed = (data.byteLength * 8) / duration / 1000000;

    return speed;
}


// Mengukur kecepatan upload
async function measureUpload() {
    const data = new Uint8Array(2 * 1024 * 1024);

    const start = performance.now();

    const response = await fetch("/api/upload", {
        method: "POST",
        headers: {
            "Content-Type": "application/octet-stream"
        },
        body: data
    });

    if (!response.ok) {
        throw new Error("Upload gagal");
    }

    const result = await response.json();
    const end = performance.now();

    const duration = (end - start) / 1000;
    const speed =
        (result.bytes_received * 8) / duration / 1000000;

    return speed;
}


// Mengirim hasil pengujian ke Flask
async function saveTestResult(results) {
    const response = await fetch("/api/save-result", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(results)
    });

    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.message || "Gagal menyimpan hasil");
    }

    return result;
}


// Menjalankan seluruh pengujian
startButton.addEventListener("click", async function () {
    startButton.disabled = true;

    statusText.textContent = "Sedang mengukur koneksi internet...";

    downloadText.textContent = "-";
    uploadText.textContent = "-";
    pingText.textContent = "-";
    jitterText.textContent = "-";

    try {
        const pingResult = await measurePing();
        pingText.textContent = pingResult.ping.toFixed(2);

        statusText.textContent = "Mengukur download...";

        const downloadSpeed = await measureDownload();
        downloadText.textContent = downloadSpeed.toFixed(2);

        statusText.textContent = "Mengukur upload...";

        const uploadSpeed = await measureUpload();
        uploadText.textContent = uploadSpeed.toFixed(2);

        jitterText.textContent = pingResult.jitter.toFixed(2);

        const results = {
            download_mbps: downloadSpeed,
            upload_mbps: uploadSpeed,
            ping_ms: pingResult.ping,
            jitter_ms: pingResult.jitter
        };

        statusText.textContent = "Menyimpan hasil pengujian...";

        await saveTestResult(results);

        statusText.textContent =
            "Pengujian berhasil dan hasil berhasil disimpan!";

    } catch (error) {
        statusText.textContent = "Pengujian gagal: " + error.message;
        console.error(error);

    } finally {
        startButton.disabled = false;
    }
});
