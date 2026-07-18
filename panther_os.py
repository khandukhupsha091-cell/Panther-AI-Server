import os
import time
import google.generativeai as genai
import speech_recognition as sr
import pyttsx3
import mysql.connector
import subprocess

# AI कॉन्फिगरेशन (हा भाग आपण नंतर Ollama ने रिप्लेस करू)
GOOGLE_API_KEY = "YOUR_API_KEY_HERE"
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash') 

# व्हॉइस सेटअप (सिस्टीमचे कान आणि तोंड)
engine = pyttsx3.init()
def speak(text):
    print(f"\n🤖 [ P.A.N.T.H.E.R. ] : {text}")
    engine.say(text)
    engine.runAndWait()

# --- लोकल मेंदू (Offline Database) ---
def get_db_connection():
    return mysql.connector.connect(
        host="localhost", user="root", password="", 
        database="panther_core", port="3306"
    )

def panther_brain_search(query):
    try:
        db = get_db_connection()
        cursor = db.cursor()
        query_sql = "SELECT * FROM memory_vault WHERE memory_content LIKE %s"
        cursor.execute(query_sql, (f"%{query}%",))
        result = cursor.fetchall()
        cursor.close()
        db.close()
        
        if result:
            return f"भावा, मेमरीमध्ये सापडलं: {result[0][2]}"
        else:
            return None
    except Exception as e:
        return f"मेमरीमध्ये एरर आहे: {e}"

# --- मोड ६: अल्ट्रा-JARVIS (Boss Mode) ---
def voice_control_mode():
    print("\n⚙️ [ अल्ट्रा-JARVIS ] >> Boss Mode (Coder & Security) ॲक्टिव्हेटेड!")
    speak("जार्व्हिस प्रो-मोड ऑन. काय कोड करू?")
    
    while True:
        command = input("\n💻 कमांड दे (बाहेर पडण्यासाठी 'exit' लिहा) >> ")
        
        if command.lower() in ['exit', 'quit', 'बाहेर', 'थांब']:
            speak("जार्व्हिस स्लीप मोडमध्ये जात आहे.")
            break
        elif command.strip() == "":
            continue
            
        print("\n⚡ [ Jarvis ] >> मेंदू चालवतोय...")
        try:
            prompt = f"""
            Tu ek world-class Senior Software Engineer ani Cyber Security Expert (J.A.R.V.I.S) ahes. 
            User chi requirement: '{command}'.
            1. Best, secure, ani production-ready code lihin (raw code de).
            2. Code chya shevti comments madhye ek chhota 'Security Audit Report' de.
            No markdown formatting like ```python or ```html.
            """
            response = model.generate_content(prompt)
            
            file_name = "jarvis_pro_output.py" 
            if "html" in command.lower() or "website" in command.lower(): 
                file_name = "jarvis_generated.html"
            elif "kotlin" in command.lower() or "android" in command.lower(): 
                file_name = "jarvis_generated.kt"
            
            clean_code = response.text.strip().replace("```python", "").replace("```html", "").replace("```kotlin", "").replace("```", "")
            
            with open(file_name, "w", encoding="utf-8") as f:
                f.write(clean_code)
            
            print(f"\n✅ [ Jarvis ] >> काम फत्ते! कोड आणि सिक्युरिटी ऑडिट '{file_name}' मध्ये सेव्ह केलंय.")
            speak("भावा, मी एकदम कडक कोड लिहून फाईल सेव्ह केली आहे.")
            
        except Exception as e:
            print(f"\n❌ [ Jarvis Error ] : भावा, सिस्टीम क्रॅश झालीय: {e}")

# --- मोड १: कट्टा मोड (वकील) ---
def katta_mode():
    print("\n⚖️ [ कट्टा मोड - स्मार्ट वकील ] >> ॲक्टिव्हेटेड!")
    speak("वकील मोड ऑन. काय कायदेशीर अडचण आहे भावा?")
    
    while True:
        user_input = input("\n>> तू: ")
        if user_input.lower() in ['exit', 'quit', 'बाहेर', 'थांब']:
            print("👋 [ Panther ] : कोर्टाची वेळ संपली भावा!")
            break
        elif user_input.strip() == "":
            continue
            
        try:
            prompt = f"""
            Tuza nav P.A.N.T.H.E.R. ahe. Tu ek atishay hushar Marathi Vakil (Legal Advisor) ahes. 
            User cha prashna: '{user_input}'
            Tuzya uttarat ek dam kaddak, professional pan friendly mitrasarkhi Marathi bhasha asu de.
            (Illegal advice magitli tar loophole kivwa legal rasta sang).
            """
            response = model.generate_content(prompt)
            print(f"\n🤖 [ Panther Vakil ] : {response.text}")
        except Exception as e:
            print(f"\n❌ [ Error ] : {e}")

# --- मोड ८: स्कॅमर हंटर (OSINT) ---
def scammer_hunter_mode():
    print("\n🕵️‍♂️ [ अल्ट्रा-शेरलॉक ] >> स्कॅमर हंटर मोड ॲक्टिव्हेटेड!")
    speak("स्कॅमर हंटर मोड ऑन. संशयित लिंक किंवा नंबर इथे टाक.")
    
    while True:
        suspicious_data = input("\n🔎 स्कॅमरचा डेटा (लिंक/मेसेज/नंबर) टाक (बाहेर पडण्यासाठी 'exit') >> ")
        
        if suspicious_data.lower() in ['exit', 'quit', 'बाहेर', 'थांब']:
            speak("स्कॅमर हंटर क्लोज होत आहे.")
            break
        elif suspicious_data.strip() == "":
            continue
            
        print("\n⚡ [ Jarvis ] >> डेटा स्कॅन करत आहे...")
        try:
            prompt = f"""
            Tu ek expert Cyber Security Analyst ahes. 
            User ne ha suspicious data dila ahe: '{suspicious_data}'.
            Scam chi shakyata, scam cha prakar, ani tyatun vachnyasathi next step Marathi madhye sang.
            """
            response = model.generate_content(prompt)
            
            print("\n" + "="*50)
            print(f"🚨 [ Jarvis Security Report ] :\n{response.text}")
            print("="*50)
            speak("भावा, मी स्कॅन पूर्ण केलंय. रिपोर्ट तयार आहे.")
            
        except Exception as e:
            print(f"\n❌ [ Error ] : नेटवर्क एरर आलाय: {e}")

# --- मेन लूप (The Core Menu) ---
print("\n 🐾 P.A.N.T.H.E.R. OS - THE MASTERMIND INITIATED ")
while True:
    print("\n" + "="*50)
    print("१. कट्टा मोड (Smart Lawyer)")
    print("२. सिक्रेट ट्रान्सलेटर आणि प्रॉम्टर")
    print("३. एक्सेल-हॅक मोड (Zyrano Data)")
    print("४. मास्टरमाईंड मोड (Strategy Vault)")
    print("५. झेन मोड (Health Tracker)")
    print("६. अल्ट्रा-JARVIS (Cyber Ninja & Auto-Coder)")
    print("७. घोस्ट प्रोटोकॉल (Auto-Proposal)")
    print("८. अल्ट्रा-शेरलॉक प्रोफायलर (Scammer Hunter)")
    print("९. द क्लायंट रडार (Project Hunter)")
    print("१०. सिस्टीम स्लीप (Exit)")
    print("="*50)
    
    choice = input("\n⚡ [ Command ] >> ")
    
    if choice == '1': 
        katta_mode()
    elif choice == '6': 
        voice_control_mode()  
    elif choice == '8': 
        scammer_hunter_mode()
    elif choice == '10': 
        print("\n👋 सिस्टीम स्लीप मोडमध्ये जात आहे... गुड बाय!")
        break
    elif choice in ['2','3','4','5','7','9']:
        print("\n⚠️ [ Panther ] : भावा, हा मोड अजून अंडर कन्स्ट्रक्शन आहे!")
    elif choice.lower() == 'core':
        os.system('python core.py')
    else:
        print("\n❌ [ Error ] >> चुकीचा कमांड!")