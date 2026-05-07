"""
AI Module: Simple Chatbot for Project Management
"""

class ProjectChatbot:
    def __init__(self):
        self.responses = {
            "kertas cadangan": "📝 **Cara buat Kertas Cadangan:**\n\n1. Guna modul Projek (CRUD) dalam sistem\n2. Pastikan tempoh projek < 24 bulan\n3. Sertakan anggaran kos dan tempoh\n4. Nyatakan PIC dan kontraktor",
            
            "tapak tanah": "🏞️ **Selesaikan Isu Tapak Tanah:**\n\n1. Hubungi Pejabat Tanah Negeri\n2. Dapatkan surat sokongan agensi\n3. Rujuk ke Jawatankuasa Tanah\n4. Gunakan modul Isu Rentas untuk rekod",
            
            "tender": "⚡ **Percepatkan Proses Tender:**\n\n1. Guna e-perolehan\n2. Gunakan kontraktor pra-lulus\n3. Fast-track untuk nilai <RM50j",
            
            "kontraktor": "🏗️ **Masalah Kontraktor:**\n\n1. Keluarkan notis show-cause\n2. Panggil mesyuarat prestasi\n3. Rekod dalam sistem kontraktor",
            
            "status": "📊 **Semak Status Projek:**\n\nGuna modul Dashboard Utama atau Virtual War Room"
        }
    
    def chat(self, message):
        msg_lower = message.lower()
        
        for key, response in self.responses.items():
            if key in msg_lower:
                return response
        
        return """Saya tidak faham soalan anda. Sila tanya tentang:

📝 kertas cadangan - Cara buat kertas cadangan
🏞️ tapak tanah - Selesaikan isu tanah
⚡ tender - Percepatkan proses tender
🏗️ kontraktor - Atasi masalah kontraktor
📊 status - Semak status projek"""

def get_chatbot():
    return ProjectChatbot()
