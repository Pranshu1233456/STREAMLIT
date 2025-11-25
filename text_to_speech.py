import streamlit as st
from gtts import gTTS

st.title('Text To Speech App :)')
language_opt={
     'Hindi': 'hi',
     'English': 'en',
     'Telugu' : 'ta',
      'Marathi': 'mr', 
}
language=st.selectbox('Choose Language',list(language_opt.keys()))
text_inp=st.text_area('Enter text to conver speech')
if st.button('convert to speech'):
    if text_inp=='':
        st.error('Please enter some text|')
    else:
        lang_code=language_opt[language]
        tts=gTTS(text=text_inp,lang=lang_code)
        audio_file='tts_gtts.wav'
        tts.save(audio_file)
        st.audio(audio_file)
        st.success(f'Audio generated in (language)')
        
  
