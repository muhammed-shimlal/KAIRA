class AudioPlayer {
    constructor() {
        this.player = document.getElementById("tv-audio-player");
    }

    play(audioRef) {
        if (!audioRef) return;
        console.log("Playing audio reference:", audioRef);
        Avatar.setState("speaking");

        // In a real implementation, audioRef could be a URL or Base64 data URI
        this.player.src = audioRef;
        this.player.play().catch(e => {
            console.warn("Audio playback failed (usually due to browser autoplay policies):", e);
        });

        this.player.onended = () => {
            Avatar.setState("idle");
        };
    }
}
const TVAudio = new AudioPlayer();
