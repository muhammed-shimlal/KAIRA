package com.kaira.voicesatellite.boot;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.util.Log;
import com.kaira.voicesatellite.services.VoiceSatelliteService;

public class BootCompletedReceiver extends BroadcastReceiver {
    private static final String TAG = "BootCompletedReceiver";

    @Override
    public void onReceive(Context context, Intent intent) {
        if (Intent.ACTION_BOOT_COMPLETED.equals(intent.getAction())) {
            Log.i(TAG, "Device booted. Starting VoiceSatelliteService.");
            Intent serviceIntent = new Intent(context, VoiceSatelliteService.class);
            context.startService(serviceIntent);
        }
    }
}
