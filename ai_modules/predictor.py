"""
AI Module: Predictive Analytics
"""

class RiskPredictor:
    def predict(self, project_data):
        risk_score = 0
        risk_factors = []
        
        tempoh = project_data.get('tempoh_bulan', 0)
        if tempoh > 24:
            risk_score += 30
            risk_factors.append("Tempoh projek melebihi 24 bulan")
        elif tempoh > 18:
            risk_score += 15
        
        belanja_pct = (project_data.get('belanja_semasa', 0) / 
                      max(project_data.get('belanja_diluluskan', 1), 1)) * 100
        if belanja_pct < 20:
            risk_score += 35
            risk_factors.append(f"Perbelanjaan rendah ({belanja_pct:.1f}%)")
        
        lokasi = project_data.get('lokasi', '')
        if lokasi in ['Sabah', 'Sarawak', 'Kelantan']:
            risk_score += 15
            risk_factors.append(f"Lokasi pedalaman ({lokasi})")
        
        if risk_score >= 60:
            risk_level = 'High'
            recommendations = ["🚨 Eskalasi ke Jawatankuasa Task Force", "📋 Audit khas dalam 14 hari"]
        elif risk_score >= 30:
            risk_level = 'Medium'
            recommendations = ["⚠️ Pemantauan rapi mingguan", "📊 Laporan setiap 2 minggu"]
        else:
            risk_level = 'Low'
            recommendations = ["✅ Teruskan pemantauan biasa"]
        
        return {
            'risk_level': risk_level,
            'risk_score': risk_score,
            'risk_factors': risk_factors,
            'recommendations': recommendations
        }

def predict_risk(project_data):
    predictor = RiskPredictor()
    return predictor.predict(project_data)
