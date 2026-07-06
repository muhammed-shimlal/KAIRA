package com.kaira.voicesatellite.activities;

import android.app.Activity;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.ServiceConnection;
import android.content.SharedPreferences;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.IBinder;
import android.util.Log;
import android.view.View;
import android.widget.TextView;

import com.kaira.voicesatellite.R;
import com.kaira.voicesatellite.services.VoiceSatelliteService;

public class MainActivity extends Activity {
    private static final String TAG = "MainActivity";
    private VoiceSatelliteService mService;
    private boolean mBound = false;
    private Handler mHandler = new Handler();
    
    private ServiceConnection connection = new ServiceConnection() {
        @Override
        public void onServiceConnected(ComponentName className, IBinder service) {
            VoiceSatelliteService.LocalBinder binder = (VoiceSatelliteService.LocalBinder) service;
            mService = binder.getService();
            mBound = true;
        }

        @Override
        public void onServiceDisconnected(ComponentName arg0) {
            mBound = false;
        }
    };

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        
        SharedPreferences prefs = getSharedPreferences("KAIRA_Settings", MODE_PRIVATE);
        if (prefs.getBoolean("is_first_run", true)) {
            startActivity(new Intent(this, SetupActivity.class));
            finish();
            return;
        }
        
        setContentView(R.layout.activity_main);
        
        ((TextView) findViewById(R.id.tvAppVersion)).setText("v2.0.0");
        ((TextView) findViewById(R.id.tvDevice)).setText("Device: " + Build.MODEL);
        ((TextView) findViewById(R.id.tvNode)).setText("Node: " + prefs.getString("node_name", "Unknown"));
        ((TextView) findViewById(R.id.tvRoom)).setText("Room: " + prefs.getString("room_name", "Unknown"));
        
        findViewById(R.id.btnStart).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { startService(new Intent(MainActivity.this, VoiceSatelliteService.class)); }
        });
        
        findViewById(R.id.btnStop).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { stopService(new Intent(MainActivity.this, VoiceSatelliteService.class)); }
        });

        findViewById(R.id.btnSettings).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { startActivity(new Intent(MainActivity.this, SettingsActivity.class)); }
        });
        
        findViewById(R.id.btnDiagnostics).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { startActivity(new Intent(MainActivity.this, DiagnosticsActivity.class)); }
        });
        
        findViewById(R.id.btnLogs).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { startActivity(new Intent(MainActivity.this, LogActivity.class)); }
        });
        
        findViewById(R.id.btnAbout).setOnClickListener(new View.OnClickListener() {
            @Override public void onClick(View v) { startActivity(new Intent(MainActivity.this, AboutActivity.class)); }
        });

        if (prefs.getBoolean("auto_start", true)) {
            startService(new Intent(this, VoiceSatelliteService.class));
        }
    }

    @Override
    protected void onStart() {
        super.onStart();
        Intent intent = new Intent(this, VoiceSatelliteService.class);
        bindService(intent, connection, Context.BIND_AUTO_CREATE);
        mHandler.postDelayed(updateUIRunnable, 1000);
    }

    @Override
    protected void onStop() {
        super.onStop();
        if (mBound) {
            unbindService(connection);
            mBound = false;
        }
        mHandler.removeCallbacks(updateUIRunnable);
    }
    
    private Runnable updateUIRunnable = new Runnable() {
        @Override
        public void run() {
            if (mBound && mService != null) {
                ((TextView) findViewById(R.id.tvBackendStatus)).setText("Backend: " + (mService.isConnected() ? "ONLINE" : "OFFLINE"));
                ((TextView) findViewById(R.id.tvMicStatus)).setText("Mic: " + (mService.isRecording() ? "RECORDING" : "IDLE"));
                ((TextView) findViewById(R.id.tvPackets)).setText(String.format("Packets: %d Sent / %d Recv", mService.getPacketsSent(), mService.getPacketsReceived()));
            } else {
                ((TextView) findViewById(R.id.tvBackendStatus)).setText("Backend: UNKNOWN");
            }
            mHandler.postDelayed(this, 1000);
        }
    };
}
