# Dead Air

**Category:** Misc / Steganography  
**Difficulty:** Easy  
**Points:** 100  
**File:** `dead-air.wav`

A short recording was recovered from an unattended monitoring station. There is no speech in the recording, only a sequence of tones. Determine what the signal is communicating.

**Intended solve:** Open the WAV in a spectrogram-capable tool (Audacity works). The signal uses a small set of discrete frequencies to represent binary symbols. Identify the two tone groups, read them in time order, and convert the resulting bytes to text.

**Tools:** Audacity, Sonic Visualiser, or a short Python script.

**Organizer note:** The flag is encoded as 8-bit ASCII. No password or external service is required.
