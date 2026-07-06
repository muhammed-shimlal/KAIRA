package com.kaira.voicesatellite.activities;

import android.app.Activity;
import android.content.Context;
import android.content.pm.PackageManager;
import android.net.ConnectivityManager;
import android.net.NetworkInfo;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.os.StatFs;
import android.widget.TextView;
import com.kaira.voicesatellite.R;
import java.io.File;

public class DiagnosticsActivity extends Activity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_diagnostics);

        ((TextView) findViewById(R.id.tvMfg)).setText("Manufacturer: " + Build.MANUFACTURER);
        ((TextView) findViewById(R.id.tvModel)).setText("Model: " + Build.MODEL);
        ((TextView) findViewById(R.id.tvAndroid)).setText("Android: " + Build.VERSION.RELEASE);
        ((TextView) findViewById(R.id.tvCpu)).setText("CPU: " + Build.CPU_ABI);
        
        long totalMemory = Runtime.getRuntime().totalMemory() / (1024 * 1024);
        ((TextView) findViewById(R.id.tvRam)).setText("RAM (App): " + totalMemory + " MB");

        try {
            File path = Environment.getDataDirectory();
            StatFs stat = new StatFs(path.getPath());
            long blockSize = stat.getBlockSize();
            long totalBlocks = stat.getBlockCount();
            long totalSize = (totalBlocks * blockSize) / (1024 * 1024);
            ((TextView) findViewById(R.id.tvStorage)).setText("Storage: " + totalSize + " MB");
        } catch (Exception e) {
            ((TextView) findViewById(R.id.tvStorage)).setText("Storage: Unknown");
        }

        ConnectivityManager cm = (ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE);
        NetworkInfo activeNetwork = cm.getActiveNetworkInfo();
        boolean isConnected = activeNetwork != null && activeNetwork.isConnectedOrConnecting();
        ((TextView) findViewById(R.id.tvInternet)).setText("Internet: " + (isConnected ? "Available" : "Unavailable"));

        boolean hasMic = getPackageManager().hasSystemFeature(PackageManager.FEATURE_MICROPHONE);
        ((TextView) findViewById(R.id.tvPermMic)).setText("Mic Hardware: " + (hasMic ? "Yes" : "No"));
        
        boolean micPerm = checkCallingOrSelfPermission(android.Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED;
        ((TextView) findViewById(R.id.tvPermMic)).append(" (Perm: " + (micPerm ? "Granted" : "Denied") + ")");
        
        boolean wakePerm = checkCallingOrSelfPermission(android.Manifest.permission.WAKE_LOCK) == PackageManager.PERMISSION_GRANTED;
        ((TextView) findViewById(R.id.tvPermWakeLock)).setText("WakeLock Perm: " + (wakePerm ? "Granted" : "Denied"));
        
        boolean inetPerm = checkCallingOrSelfPermission(android.Manifest.permission.INTERNET) == PackageManager.PERMISSION_GRANTED;
        ((TextView) findViewById(R.id.tvPermInternet)).setText("Internet Perm: " + (inetPerm ? "Granted" : "Denied"));
    }
}
