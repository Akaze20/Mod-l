import speech_recognition as sr

# Kullanmak istediğin mikrofonun index'ini buradan seç (örneğin: 1)
mic_index = 1

recognizer = sr.Recognizer()

with sr.Microphone(device_index=mic_index) as source:
    print("Konuşmaya başlayabilirsin...")
    recognizer.adjust_for_ambient_noise(source)  # Ortam gürültüsünü ayarlar
    audio = recognizer.listen(source)

    print("Ses kaydedildi, tanımlanıyor...")

    try:
        text = recognizer.recognize_google(audio, language="tr-TR")  # Türkçe tanıma
        print("Tanımlanan metin: ", text)
    except sr.UnknownValueError:
        print("Söylediğini anlayamadım.")
    except sr.RequestError as e:
        print("Google servisine erişilemedi; Hata: {0}".format(e))
