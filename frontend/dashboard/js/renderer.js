class ResponsePackageRenderer {
    constructor() {
        this.cardsContainer = document.getElementById("cards-container");
    }

    render(responsePackage) {
        console.log("Rendering Response Package:", responsePackage);

        Layouts.switchLayout(responsePackage.dashboard_layout);

        if (responsePackage.speech_text) {
            Avatar.setState("idle", responsePackage.speech_text);
        }

        // Play Audio by fetching /audio/{audio_id}
        if (responsePackage.speech && responsePackage.speech.audio_id) {
            const audioUrl = `http://localhost:8000/audio/${responsePackage.speech.audio_id}`;
            TVAudio.play(audioUrl);
        }
    }
}
const Renderer = new ResponsePackageRenderer();
