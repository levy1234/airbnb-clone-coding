from midiutil import MIDIFile

# MIDI 파일 생성
midi = MIDIFile(1)  # 트랙 하나
track = 0
time = 0
tempo = 90   # 마을은 차분한 90 BPM
channel = 0
volume = 100

midi.addTempo(track, time, tempo)

# 밝은 분위기의 C major 코드 진행
notes = [60, 64, 67, 72]  # C chord (C E G C)
for i in range(4):
    for note in notes:
        midi.addNote(track, channel, note, time, 1, volume)
        time += 1

# 반복되는 간단한 멜로디
melody = [72, 74, 76, 77, 76, 74, 72, 69]  # C-D-E-F-E-D-C-A
for note in melody:
    midi.addNote(track, channel, note, time, 1, volume)
    time += 1

# 저장
with open("village_theme.mid", "wb") as output_file:
    midi.writeFile(output_file)
