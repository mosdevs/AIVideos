import pathlib,json,re
job=pathlib.Path('src/jobs/100 Words a Day');p=job/'.work/project/timing'
norm=lambda s: re.sub(r'\s+',' ',s).strip()
script=norm((job/'script.txt').read_text(encoding='utf-8-sig'))
joined=norm(' '.join((job/f'VoiceSegments/S{i:02}.txt').read_text(encoding='utf-8-sig') for i in range(1,23)))
result=dict(all_22_scene_texts_match_final_script=script==joined,final_script_word_count=len(script.split()),joined_scene_text_word_count=len(joined.split()),audio_content_verification='Existing independent audio-only provider checks in VoiceSegments/content-check-S01-S12.json and content-check-S13-S22.json: 0.99726 and 1.0 match ratios; only altogether/all together spelling difference. No new external transcription sent.')
(p/'script-verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
