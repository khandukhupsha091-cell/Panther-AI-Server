import requests
import mysql.connector

print("🕵️‍♂️ Ultra-Sherlock Profiler Initiated...")
print("📡 Scanning digital footprints...\n")

# १. इंटरनेटवरून टार्गेटची माहिती काढणे (API Call)
url = "https://randomuser.me/api/"
response = requests.get(url)
data = response.json()

target_info = data['results'][0]
full_name = f"{target_info['name']['first']} {target_info['name']['last']}"
location = f"{target_info['location']['city']}, {target_info['location']['country']}"
memory_text = f"Target Profiled: {full_name} from {location}"

print(f"🎯 Target Found: {full_name}")
print(f"📍 Location Profile: {location}")

# २. मिळालेली माहिती P.A.N.T.H.E.R. च्या मेंदूत सेव्ह करणे (MySQL Database)
try:
    panther_db = mysql.connector.connect(
      host="localhost",
      user="root",
      password="",
      database="panther_core",
      port="3306"
    )
    cursor = panther_db.cursor()
    
    # डेटाबेसमध्ये टाकण्याची कमांड (इथे सर्व कॉलम्स ॲड केले आहेत)
    sql = "INSERT INTO memory_vault (target_name, memory_content, mode_name, idea_text) VALUES (%s, %s, %s, %s)"
    val = (full_name, memory_text, "Ultra-Sherlock", "Automated Profiling")
    cursor.execute(sql, val)
    panther_db.commit() # हा बदल कायमस्वरूपी सेव्ह करण्यासाठी
    
    print("✅ Profiling Complete & Saved to Core Memory Vault!")

except Exception as e:
    print(f"❌ Memory Error: {e}")