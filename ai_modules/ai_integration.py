"""
AI Integration Hub - Main Module
"""

from . import predictor
from . import chatbot
from . import analyzer

class AIIntegration:
    def __init__(self):
        self._chatbot = chatbot.get_chatbot()
    
    def predict_risk(self, project_data):
        return predictor.predict_risk(project_data)
    
    def chat(self, message):
        return self._chatbot.chat(message)
    
    def analyze_project(self, project_data, historical_spending):
        return analyzer.analyze_project(project_data, historical_spending)
    
    def get_complete_analysis(self, project_data, historical_spending):
        risk = self.predict_risk(project_data)
        analysis = self.analyze_project(project_data, historical_spending)
        
        return {
            'risk_assessment': risk,
            'anomaly_detection': {
                'has_anomalies': len(analysis.get('anomalies', [])) > 0,
                'anomaly_count': len(analysis.get('anomalies', [])),
                'anomalies': analysis.get('anomalies', [])
            },
            'executive_summary': {
                'text': f"Risk Level: {risk['risk_level']} | Score: {risk['risk_score']}",
                'risk_level': risk['risk_level'],
                'requires_action': risk['risk_level'] in ['High', 'Medium']
            }
        }

_ai_hub = None

def get_ai_hub():
    global _ai_hub
    if _ai_hub is None:
        _ai_hub = AIIntegration()
    return _ai_hub
