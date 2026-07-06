package com.kaira.voicesatellite.websocket;

import android.util.Log;
import org.java_websocket.client.WebSocketClient;
import org.java_websocket.handshake.ServerHandshake;
import java.net.URI;
import java.nio.ByteBuffer;

public class WebSocketTransport implements VoiceTransport {
    private static final String TAG = "WebSocketTransport";
    private WebSocketClient client;
    private URI uri;
    private boolean connected = false;

    public WebSocketTransport(String url) {
        try {
            this.uri = new URI(url);
        } catch (Exception e) {
            Log.e(TAG, "Invalid URI", e);
        }
    }

    @Override
    public void connect() {
        if (uri == null) return;
        client = new WebSocketClient(uri) {
            @Override
            public void onOpen(ServerHandshake handshakedata) {
                Log.i(TAG, "Connected to KAIRA backend");
                connected = true;
            }

            @Override
            public void onMessage(String message) {
                Log.i(TAG, "Message received: " + message);
            }

            @Override
            public void onClose(int code, String reason, boolean remote) {
                Log.i(TAG, "Disconnected: " + reason);
                connected = false;
                // Simple reconnect logic would go here
            }

            @Override
            public void onError(Exception ex) {
                Log.e(TAG, "WebSocket error", ex);
            }
        };
        client.connect();
    }

    @Override
    public void disconnect() {
        if (client != null) {
            client.close();
        }
    }

    @Override
    public void sendAudio(byte[] data, int length) {
        if (connected && client != null && client.isOpen()) {
            ByteBuffer buffer = ByteBuffer.wrap(data, 0, length);
            client.send(buffer);
        }
    }

    @Override
    public boolean isConnected() {
        return connected;
    }
}
