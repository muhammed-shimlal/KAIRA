package com.kaira.voicesatellite.activities;

import android.app.Activity;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.CheckBox;
import android.widget.EditText;
import android.widget.TextView;
import com.kaira.voicesatellite.R;

public class SetupActivity extends Activity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        
        SharedPreferences prefs = getSharedPreferences("KAIRA_Settings", MODE_PRIVATE);
        boolean isFirstRun = prefs.getBoolean("is_first_run", true);
        
        if (!isFirstRun) {
            startActivity(new Intent(this, MainActivity.class));
            finish();
            return;
        }

        setContentView(R.layout.activity_setup);

        final EditText etIp = (EditText) findViewById(R.id.etBackendIp);
        final EditText etPort = (EditText) findViewById(R.id.etBackendPort);
        final EditText etNode = (EditText) findViewById(R.id.etNodeName);
        final EditText etRoom = (EditText) findViewById(R.id.etRoomName);
        final EditText etLang = (EditText) findViewById(R.id.etLanguage);
        final CheckBox cbAutoStart = (CheckBox) findViewById(R.id.cbAutoStart);
        final CheckBox cbAutoReconnect = (CheckBox) findViewById(R.id.cbAutoReconnect);
        Button btnFinish = (Button) findViewById(R.id.btnFinishSetup);

        btnFinish.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                SharedPreferences.Editor editor = prefs.edit();
                editor.putString("backend_address", etIp.getText().toString());
                try {
                    editor.putInt("backend_port", Integer.parseInt(etPort.getText().toString()));
                } catch (NumberFormatException e) {
                    editor.putInt("backend_port", 8000);
                }
                editor.putString("node_name", etNode.getText().toString());
                editor.putString("room_name", etRoom.getText().toString());
                editor.putString("language", etLang.getText().toString());
                editor.putBoolean("auto_start", cbAutoStart.isChecked());
                editor.putBoolean("auto_reconnect", cbAutoReconnect.isChecked());
                editor.putBoolean("is_first_run", false);
                editor.apply();

                startActivity(new Intent(SetupActivity.this, MainActivity.class));
                finish();
            }
        });
    }
}
