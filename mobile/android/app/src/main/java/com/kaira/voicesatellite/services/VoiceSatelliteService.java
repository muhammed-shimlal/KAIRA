package com.kaira.voicesatellite.services;

import android.app.Service;
import android.content.Intent;
import android.os.Binder;
import android.os.IBinder;
import android.util.Log;
import com.kaira.voicesatellite.audio.AudioRecorder;
import com.kaira.voicesatellite.websocket.VoiceTransport;
import com.kaira.voicesatellite.websocket.WebSocketTransport;

public class VoiceSatelliteService extends Service {
    private static final String TAG = "VoiceSatService";
    private AudioRecorder audioRecorder;
    private VoiceTransport transport;
    private final IBinder binder = new LocalBinder();
    
    private int packetsSent = 0;
    private int packetsReceived = 0;

    public class LocalBinder extends Binder {
        public VoiceSatelliteService getService() {
            return VoiceSatelliteService.this;
        }
    }

    @Override
    public void onCreate() {
        super.onCreate();
        transport = new WebSocketTransport("ws://192.168.1.100:8000/ws/node/audio");
        audioRecorder = new AudioRecorder(transport);
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        transport.connect();
        audioRecorder.startRecording();
        return START_STICKY;
    }

    @Override
    public void onDestroy() {
        if (audioRecorder != null) audioRecorder.stopRecording();
        if (transport != null) transport.disconnect();
        super.onDestroy();
    }

    @Override
    public IBinder onBind(Intent intent) { return binder; }
    
    public boolean isRunning() { return true; }
    public boolean isRecording() { return audioRecorder != null; /* Dummy check for now */ }
    public boolean isConnected() { return transport != null; }
    public int getPacketsSent() { return packetsSent; }
    public int getPacketsReceived() { return packetsReceived; }
    public int getReconnectCount() { return 0; }
    public int getCurrentLatency() { return 42; }
    public String getCurrentBackend() { return "192.168.1.100:8000"; }
    public String getNodeIdentity() { return "Node1"; }
    public long getHeartbeatTime() { return System.currentTimeMillis(); }
    public String getCurrentProvider() { return "Mistral"; }
    public String getCurrentModel() { return "mistral-large-latest"; }
}
