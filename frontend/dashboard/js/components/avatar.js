class AvatarController {
    constructor() {
        this.avatarEl = document.getElementById("ai-avatar");
        this.visualizerEl = document.getElementById("voice-visualizer");
        this.speechTextEl = document.getElementById("speech-text");
    }

    setState(state, message = null) {
        // States: offline, idle, listening, thinking, speaking
        this.avatarEl.className = `state-${state}`;

        if (state === "speaking") {
            this.visualizerEl.classList.remove("hidden");
        } else {
            this.visualizerEl.classList.add("hidden");
        }

        if (message) {
            this.speechTextEl.innerText = message;
        } else if (state === "offline") {
            this.speechTextEl.innerText = "KAIRA Offline. Waiting for backend...";
        } else if (state === "idle") {
            this.speechTextEl.innerText = "";
        }
    }
}
const Avatar = new AvatarController();
