from flask import Flask, render_template, send_from_directory, abort
import os

app = Flask(__name__)

# Configuration: Point this to your scraped folder
MANGA_DIR = "solo-leveling"

def get_all_episodes():
    """Returns a sorted list of episode folder names."""
    if not os.path.exists(MANGA_DIR):
        return []
    return sorted([d for d in os.listdir(MANGA_DIR) if os.path.isdir(os.path.join(MANGA_DIR, d))])

@app.route('/')
def index():
    episodes = get_all_episodes()
    return render_template('index.html', episodes=episodes)

@app.route('/viewer/<ep_id>')
def viewer(ep_id):
    all_eps = get_all_episodes()
    if ep_id not in all_eps:
        abort(404)

    # Navigation Logic
    current_index = all_eps.index(ep_id)
    prev_ep = all_eps[current_index - 1] if current_index > 0 else None
    next_ep = all_eps[current_index + 1] if current_index < len(all_eps) - 1 else None

    # Image Sorting Logic (Handles ep0001_1.jpg, ep0001_10.jpg correctly)
    ep_path = os.path.join(MANGA_DIR, ep_id)
    try:
        images = sorted(
            [f for f in os.listdir(ep_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))],
            key=lambda x: int(x.split('_')[-1].split('.')[0])
        )
    except (ValueError, IndexError):
        # Fallback if filename doesn't have an underscore
        images = sorted([f for f in os.listdir(ep_path)])

    return render_template('index.html', 
                           images=images, 
                           current_ep=ep_id, 
                           prev_ep=prev_ep, 
                           next_ep=next_ep)

@app.route('/manga_files/<path:filename>')
def serve_manga(filename):
    return send_from_directory(MANGA_DIR, filename)

if __name__ == '__main__':
    # Ensure folder exists
    if not os.path.exists(MANGA_DIR):
        os.makedirs(MANGA_DIR)
    print("Server running at http://127.0.0.1:5000")
    app.run(debug=True, port=5000)