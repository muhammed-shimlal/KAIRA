package com.kaira.voicesatellite.audio;

import android.media.AudioFormat;
import android.media.AudioRecord;
import android.media.MediaRecorder;
import android.util.Log;
import com.kaira.voicesatellite.websocket.VoiceTransport;

public class AudioRecorder {
    private static final String TAG = "AudioRecorder";
    private static final int SAMPLE_RATE = 16000;
    private static final int CHANNEL_CONFIG = AudioFormat.CHANNEL_IN_MONO;
    private static final int AUDIO_FORMAT = AudioFormat.ENCODING_PCM_16BIT;

    private AudioRecord audioRecord;
    private boolean isRecording = false;
    private Thread recordingThread;
    private VoiceTransport transport;

    public AudioRecorder(VoiceTransport transport) {
        this.transport = transport;
    }

    public void startRecording() {
        if (isRecording) return;

        int bufferSize = AudioRecord.getMinBufferSize(SAMPLE_RATE, CHANNEL_CONFIG, AUDIO_FORMAT);
        if (bufferSize < 640) bufferSize = 640;

        audioRecord = new AudioRecord(MediaRecorder.AudioSource.MIC, SAMPLE_RATE, CHANNEL_CONFIG, AUDIO_FORMAT, bufferSize);
        if (audioRecord.getState() != AudioRecord.STATE_INITIALIZED) {
            Log.e(TAG, "AudioRecord init failed");
            return;
        }

        audioRecord.startRecording();
        isRecording = true;

        recordingThread = new Thread(() -> writeAudioData(), "AudioRecordingThread");
        recordingThread.start();
        Log.i(TAG, "Recording started.");
    }

    private void writeAudioData() {
        int chunkSize = 640;
        byte[] data = new byte[chunkSize];

        while (isRecording) {
            int read = audioRecord.read(data, 0, chunkSize);
            if (read > 0 && transport.isConnected()) {
                transport.sendAudio(data, read);
            }
        }
    }

    public void stopRecording() {
        isRecording = false;
        if (audioRecord != null) {
            audioRecord.stop();
            audioRecord.release();
            audioRecord = null;
        }
    }
}
