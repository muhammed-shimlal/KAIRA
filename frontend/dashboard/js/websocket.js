class DashboardWebSocketClient {
    constructor(url) {
        this.url = url;
        this.ws = null;
        this.statusEl = document.getElementById("connection-status");
    }

    connect() {
        this.ws = new WebSocket(this.url);
        this.ws.onopen = () => {
            this.statusEl.innerText = "Online";
            this.statusEl.className = "online";
            Avatar.setState("idle");
        };
        this.ws.onmessage = (event) => {
            Renderer.render(JSON.parse(event.data));
        };
        this.ws.onclose = () => {
            this.statusEl.innerText = "Offline";
            this.statusEl.className = "offline";
            Avatar.setState("offline");
            setTimeout(() => this.connect(), 5000);
        };
    }
}
const WSClient = new DashboardWebSocketClient("ws://localhost:8000/ws/dashboard/tv-node-1");
