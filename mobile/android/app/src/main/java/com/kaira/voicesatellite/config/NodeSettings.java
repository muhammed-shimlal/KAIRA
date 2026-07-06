package com.kaira.voicesatellite.config;

import android.content.Context;
import android.content.SharedPreferences;

public class NodeSettings {
    private static final String PREFS_NAME = "KAIRA_Settings";

    public String backendAddress;
    public int backendPort;
    public boolean autoStart;
    public boolean autoReconnect;
    public int sampleRate;
    public int chunkSize;
    public String language;
    public int heartbeatInterval;

    public NodeSettings(Context context) {
        SharedPreferences prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
        backendAddress = prefs.getString("backend_address", "192.168.1.100");
        backendPort = prefs.getInt("backend_port", 8000);
        autoStart = prefs.getBoolean("auto_start", true);
        autoReconnect = prefs.getBoolean("auto_reconnect", true);
        sampleRate = prefs.getInt("sample_rate", 16000);
        chunkSize = prefs.getInt("chunk_size", 1024);
        language = prefs.getString("language", "en-US");
        heartbeatInterval = prefs.getInt("heartbeat_interval", 5000);
    }
}
