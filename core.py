import mysql.connector
import subprocess

# १. डेटाबेस कनेक्शन
def get_db_connection():
    return mysql.connector.connect(
        host="localhost", user="root", password="", 
        database="panther_core", port="3306"
    )

# २. मेंदू (Brain Logic) - सर्च फंक्शन
def panther_brain_search(query):
    try:
        db = get_db_connection()
        cursor = db.cursor()
        
        # कोअर मेमरीमध्ये शोधणे
        query_sql = "SELECT * FROM memory_vault WHERE memory_content LIKE %s"
        cursor.execute(query_sql, (f"%{query}%",))
        result = cursor.fetchall()
        
        cursor.close()
        db.close()
        
        if result:
            return f"भावा, मेमरीमध्ये सापडलं: {result[0][2]}"
        else:
            # जर सापडलं नाही तर शेरलॉकला कामाला लाव
            return sherlock_auto_trigger(query)
    except Exception as e:
        return f"❌ डेटाबेस एरर: {e}"

# ३. ऑटो-शेरलॉक ट्रिगर
def sherlock_auto_trigger(target):
    print(f"\n🔍 [ Panther ] >> मेमरी रिकामी आहे. इंटरनेटवर शोधतोय: {target}...")
    try:
        # शेरलॉक रन करणे
        result = subprocess.run(['python', 'sherlock.py', target], capture_output=True, text=True)
        return f"\n🌐 [ शेरलॉक रिपोर्ट ]: \n{result.stdout[:500]}" # पहिला ५०० अक्षरांचा रिपोर्ट
    except Exception as e:
        return f"❌ शेरलॉक एरर: {e}"

# ४. मेमरी प्रिंट करणे (जेव्हा मेनूमधून '2' दाबले जाईल)
if __name__ == "__main__":
    print("\n🧠 [ Panther Core Memory ] >> डेटाबेस तपासतोय...\n")
    try:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM memory_vault")
        records = cursor.fetchall()
        
        if not records:
            print("⚠️ मेमरी व्हॉल्ट सध्या रिकामा आहे! आधी अल्ट्रा-शेरलॉक वापरून काहीतरी सेव्ह कर.")
        else:
            for row in records:
                print(f"🔹 आयडी: {row[0]} | टार्गेट: {row[1]}")
                print(f"   माहिती: {row[2]}\n")
                
        cursor.close()
        db.close()
    except Exception as e:
        print(f"❌ मेमरी लोड करताना एरर आला: {e}")