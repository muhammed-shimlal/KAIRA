package com.kaira.voicesatellite.websocket;

public interface VoiceTransport {
    void connect();
    void disconnect();
    void sendAudio(byte[] data, int length);
    boolean isConnected();
}
