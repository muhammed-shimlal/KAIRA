package com.kaira.voicesatellite.activities;

import android.app.Activity;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.CheckBox;
import android.widget.EditText;
import com.kaira.voicesatellite.R;

public class SettingsActivity extends Activity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_settings);

        final SharedPreferences prefs = getSharedPreferences("KAIRA_Settings", MODE_PRIVATE);

        final EditText etIp = (EditText) findViewById(R.id.etBackendIp);
        final EditText etPort = (EditText) findViewById(R.id.etBackendPort);
        final EditText etNode = (EditText) findViewById(R.id.etNodeName);
        final EditText etRoom = (EditText) findViewById(R.id.etRoomName);
        final EditText etLang = (EditText) findViewById(R.id.etLanguage);
        final EditText etHb = (EditText) findViewById(R.id.etHeartbeat);
        final EditText etReconn = (EditText) findViewById(R.id.etReconnect);
        final EditText etSample = (EditText) findViewById(R.id.etSampleRate);
        final EditText etChunk = (EditText) findViewById(R.id.etChunkSize);
        final EditText etVad = (EditText) findViewById(R.id.etVadThreshold);
        final CheckBox cbHttps = (CheckBox) findViewById(R.id.cbHttps);
        final CheckBox cbAutoStart = (CheckBox) findViewById(R.id.cbAutoStart);
        final CheckBox cbAutoReconnect = (CheckBox) findViewById(R.id.cbAutoReconnect);
        final CheckBox cbLogs = (CheckBox) findViewById(R.id.cbDebugLogs);
        final CheckBox cbWake = (CheckBox) findViewById(R.id.cbWakeLock);

        // Load existing
        etIp.setText(prefs.getString("backend_address", "192.168.1.100"));
        etPort.setText(String.valueOf(prefs.getInt("backend_port", 8000)));
        etNode.setText(prefs.getString("node_name", "Node 1"));
        etRoom.setText(prefs.getString("room_name", "Living Room"));
        etLang.setText(prefs.getString("language", "en-US"));
        etHb.setText(String.valueOf(prefs.getInt("heartbeat_interval", 5000)));
        etReconn.setText(String.valueOf(prefs.getInt("reconnect_interval", 3000)));
        etSample.setText(String.valueOf(prefs.getInt("sample_rate", 16000)));
        etChunk.setText(String.valueOf(prefs.getInt("chunk_size", 1024)));
        etVad.setText(String.valueOf(prefs.getInt("vad_threshold", 500)));
        
        cbHttps.setChecked(prefs.getBoolean("use_https", false));
        cbAutoStart.setChecked(prefs.getBoolean("auto_start", true));
        cbAutoReconnect.setChecked(prefs.getBoolean("auto_reconnect", true));
        cbLogs.setChecked(prefs.getBoolean("debug_logs", false));
        cbWake.setChecked(prefs.getBoolean("wake_lock", true));

        findViewById(R.id.btnSave).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                SharedPreferences.Editor editor = prefs.edit();
                editor.putString("backend_address", etIp.getText().toString());
                editor.putString("node_name", etNode.getText().toString());
                editor.putString("room_name", etRoom.getText().toString());
                editor.putString("language", etLang.getText().toString());
                
                try { editor.putInt("backend_port", Integer.parseInt(etPort.getText().toString())); } catch (Exception e) {}
                try { editor.putInt("heartbeat_interval", Integer.parseInt(etHb.getText().toString())); } catch (Exception e) {}
                try { editor.putInt("reconnect_interval", Integer.parseInt(etReconn.getText().toString())); } catch (Exception e) {}
                try { editor.putInt("sample_rate", Integer.parseInt(etSample.getText().toString())); } catch (Exception e) {}
                try { editor.putInt("chunk_size", Integer.parseInt(etChunk.getText().toString())); } catch (Exception e) {}
                try { editor.putInt("vad_threshold", Integer.parseInt(etVad.getText().toString())); } catch (Exception e) {}
                
                editor.putBoolean("use_https", cbHttps.isChecked());
                editor.putBoolean("auto_start", cbAutoStart.isChecked());
                editor.putBoolean("auto_reconnect", cbAutoReconnect.isChecked());
                editor.putBoolean("debug_logs", cbLogs.isChecked());
                editor.putBoolean("wake_lock", cbWake.isChecked());
                editor.apply();
                finish();
            }
        });

        findViewById(R.id.btnRestore).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                prefs.edit().clear().apply();
                finish();
            }
        });
    }
}
