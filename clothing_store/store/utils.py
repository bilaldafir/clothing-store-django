from googletrans import Translator

def translate_text(text, dest_lang):
    translator = Translator()
    try:
        translation = translator.translate(text, src='en', dest=dest_lang)
        return translation.text
    except Exception as e:
        return f"Translation error: {str(e)}"

def translate_to_french(text):
    return translate_text(text, 'fr')

def translate_to_arabic(text):
    return translate_text(text, 'ar')