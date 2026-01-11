function download() {
    const url = document.getElementById("url").value;

    fetch("/download", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: url })
    })
    .then(res => res.json())
    .then(data => {
        if (data.status === "success") {
            const video = document.getElementById("player");
            video.src = data.video;
            video.play();
        } else {
            alert(data.message);
        }
    });
}