import datetime
import pyttsx4
import webbrowser
from pyttsx4.voice import Voice

engine = pyttsx4.init('nsss')
voices = engine.getProperty('voices')
# print(voices[1].id)
engine.setProperty('voice', voices[14].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishme():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("good morning shritej")

def wishre():
    hour = int(datetime.datetime.now().hour)
    if hour>=12 and hour<16:
        speak("good afternoon shritej")


def wishve():
    hour = int(datetime.datetime.now().hour)
    if hour>=16 and hour<24:
        speak("good evening shritej")



if __name__ == "__main__":
    wishme()
    wishre()
    wishve()

    speak("batsy here, how can i help you.")

    while True:
        q = input('search\n').lower()

        

        if 'search in YouTube' or 'search in youtube' in q:
            speak(" searching in YouTube")
            q=q.replace("search in youtube", "")
            webbrowser.open("https://www.youtube.com/results?search_query="+q)


        if 'play' in q:
            speak("playing with Amazon prime Music")
            q=q.replace("play", "")
            webbrowser.open("https://music.amazon.in/search/"+q)

        if 'prime video' in q:
            speak("playing with Amazon prime Video")
            q=q.replace("prime video", "")
            webbrowser.open("https://www.primevideo.com/region/eu/search/ref=atv_nb_sr?phrase="+q)    

        if 'where is' in q:
            speak("searching with Apple maps")
            q=q.replace("where is", "")
            webbrowser.open("https://maps.apple.com/?address="+q)    

        if 'netflix' in q:
            speak("searching with Netflix")
            q=q.replace("netflix", "")
            webbrowser.open("https://www.netflix.com/search?q="+q)       

        if ' zee five' in q:
            speak("searching with zee5")
            q=q.replace(" zee five", "")
            webbrowser.open("https://www.zee5.com/search?q="+q)  

        if 'bing' or 'how' or 'what' in q:
            speak(" searching in bing")
            q=q.replace("bing", "")
            webbrowser.open("https://www.bing.com/search?q="+q)

        if 'time' in q:
            
            webbrowser.open("https://www.bing.com/search?q=today%27s+date+and+time&search=&form=QBLH&sp=-1&pq=today%27s+date+and+time&sc=10-21&qs=n&sk=&cvid=BB99F342872D408591D1520B51BCD28F&ghsh=0&ghacc=0&ghpl=")    
   
        if 'date' in q:
            
            webbrowser.open("https://www.bing.com/search?q=today%27s+date+&go=Search&qs=n&form=QBRE&sp=-1&pq=today%27s+date+&sc=10-13&sk=&cvid=0484B1E14963479D82582B7E9E32D585&ghsh=0&ghacc=0&ghpl=")
