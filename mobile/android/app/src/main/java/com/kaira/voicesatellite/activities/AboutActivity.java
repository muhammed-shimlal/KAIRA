package com.kaira.voicesatellite.activities;

import android.app.Activity;
import android.os.Build;
import android.os.Bundle;
import android.widget.TextView;
import com.kaira.voicesatellite.R;

public class AboutActivity extends Activity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_about);

        ((TextView) findViewById(R.id.tvVersion)).setText("KAIRA Version: 2.0.0");
        ((TextView) findViewById(R.id.tvBuild)).setText("Build: 20260706");
        ((TextView) findViewById(R.id.tvAndroidVer)).setText("Android: " + Build.VERSION.RELEASE + " (API " + Build.VERSION.SDK_INT + ")");
    }
}
