from flask import Flask, render_template, request, send_file, jsonify
import instaloader
import os
import shutil

app = Flask(__name__)

FINAL_TARGET = "/storage/emulated/0/Download"
TEMP_DIR = "temp_dl"

L = instaloader.Instaloader(
    download_pictures=False,
    download_video_thumbnails=False,
    save_metadata=False,
    post_metadata_txt_pattern=""
)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/download", methods=["POST"])
def download_reel():
    url = request.json.get("url")

    try:
        shortcode =url.rstrip("/").split("/")[-2]

        post = instaloader.Post.from_shortcode(L.context, shortcode)

        if os.path.exists(TEMP_DIR):
            shutil.rmtree(TEMP_DIR)

        L.download_post(post, target=TEMP_DIR)

        for file in os.listdir(TEMP_DIR):
            if file.endswith(".mp4"):
                source = os.path.join(TEMP_DIR, file)
                dest = os.path.join(FINAL_TARGET, f"Reel_{shortcode}.mp4")
                shutil.move(source, dest)

                return jsonify({
                    "status": "success",
                    "video": f"/video/{shortcode}"
                })

        return jsonify({"status": "error", "message": "No video found"})

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

@app.route("/video/<shortcode>")
def play_video(shortcode):
    video_path = os.path.join(FINAL_TARGET, f"Reel_{shortcode}.mp4")
    return send_file(video_path, mimetype="video/mp4")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000, debug=True)