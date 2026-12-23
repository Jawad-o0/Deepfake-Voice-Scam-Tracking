# Recording guide
A quiet-room reference contains speech with little background noise.
A noise-only sample contains room sound with nobody speaking.

For each member (ahsan, jawad, hassan):
- NAME_ref_1.wav and NAME_ref_2.wav: quiet speech at 0.5 m
- NAME_near.wav and NAME_far.wav: same test sentence at 0.5 m/3 m, different from reference
- NAME_replay_off.wav and NAME_replay_on.wav: same source replayed at 1 m, fixed volume, fan off/on
- NAME_synthetic_wav.wav and NAME_synthetic_mp3.mp3: authorized speaker-specific synthetic source and MP3 version
- Optional NAME_noise_off.wav and NAME_noise_on.wav: steady background only

Keep actual extensions. Updated notebook accepts OPUS; use converted WAV for the original notebook.
Changing an extension does not convert a file.
Record 5–10 seconds with stationary phone and consistent settings, without touching the microphone.
Prefer original WAV for clean/compression comparison; WhatsApp compression remains after WAV conversion.

Reference sentence:
Sound waves carry energy through the air and can be recorded using a microphone.

Test sentence:
Our project investigates how distance and background noise affect voice recognition.

Minimum pipeline test: spoken reference from each of two different speakers, plus one separate test clip.
