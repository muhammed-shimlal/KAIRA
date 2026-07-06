package com.kaira.voicesatellite.device;

import android.content.Context;
import android.content.SharedPreferences;
import android.os.Build;
import java.util.UUID;
import java.util.ArrayList;
import java.util.List;

public class NodeIdentity {
    private static final String PREFS_NAME = "KAIRA_NodePrefs";
    private static final String KEY_UUID = "node_uuid";
    private static final String KEY_NAME = "node_name";
    private static final String KEY_ROOM = "node_room";

    private String uuid;
    private String name;
    private String room;
    private List<NodeCapability> capabilities;

    public NodeIdentity(Context context) {
        SharedPreferences prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);

        uuid = prefs.getString(KEY_UUID, null);
        if (uuid == null) {
            uuid = UUID.randomUUID().toString();
            prefs.edit().putString(KEY_UUID, uuid).apply();
        }

        name = prefs.getString(KEY_NAME, "KAIRA Voice Satellite");
        room = prefs.getString(KEY_ROOM, "Living Room");

        capabilities = new ArrayList<>();
        capabilities.add(NodeCapability.MICROPHONE);
        capabilities.add(NodeCapability.BATTERY);
        capabilities.add(NodeCapability.NETWORK);
        // Only microphone is active on Samsung J110G
    }

    public String getUuid() { return uuid; }
    public String getName() { return name; }
    public String getRoom() { return room; }
    public List<NodeCapability> getCapabilities() { return capabilities; }
    public String getModel() { return Build.MODEL; }
    public String getManufacturer() { return Build.MANUFACTURER; }
    public int getSdkVersion() { return Build.VERSION.SDK_INT; }

    public void updateConfig(Context context, String newName, String newRoom) {
        this.name = newName;
        this.room = newRoom;
        SharedPreferences prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE);
        prefs.edit()
             .putString(KEY_NAME, newName)
             .putString(KEY_ROOM, newRoom)
             .apply();
    }
}
