package com.kaira.voicesatellite.activities;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.widget.TextView;
import com.kaira.voicesatellite.R;
import java.util.ArrayList;
import java.util.List;

public class LogActivity extends Activity {
    
    // In-memory log buffer for pure SDK 19 lightweight logging
    public static final List<String> logs = new ArrayList<>();

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_logs);

        final TextView tvLogs = (TextView) findViewById(R.id.tvLogOutput);
        
        StringBuilder sb = new StringBuilder();
        for (String log : logs) {
            sb.append(log).append("\n");
        }
        tvLogs.setText(sb.toString());

        findViewById(R.id.btnClear).setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                logs.clear();
                tvLogs.setText("");
            }
        });
    }
    
    public static void log(String message) {
        if (logs.size() > 200) {
            logs.remove(0);
        }
        logs.add(System.currentTimeMillis() + ": " + message);
    }
}
