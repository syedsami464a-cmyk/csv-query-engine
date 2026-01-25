let uploadedFile = null;

document.getElementById("uploadForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const formData = new FormData(e.target);

    // store uploaded filename
    uploadedFile = e.target.csv_files.files[0].name;

    const res = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    const data = await res.json();
    alert(data.message);
});

async function runQuery() {
    if (!uploadedFile) {
        alert("Please upload a CSV file first");
        return;
    }

    const query = document.getElementById("query").value;

    const res = await fetch("/query", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            table: uploadedFile,
            query: query
        })
    });

    const data = await res.json();
    document.getElementById("results").textContent =
        JSON.stringify(data, null, 2);
}
