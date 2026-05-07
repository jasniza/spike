"""
AI Module: Project Analyzer
"""

class ProjectAnalyzer:
    def analyze(self, project_data, historical_spending):
        risk_score = 0
        anomalies = []
        
        belanja_pct = (project_data.get('belanja_semasa', 0) / 
                      max(project_data.get('belanja_diluluskan', 1), 1)) * 100
        
        if belanja_pct < 20:
            risk_score += 40
            anomalies.append({
                'type': 'LOW_SPENDING',
                'message': f'Perbelanjaan hanya {belanja_pct:.1f}%',
                'recommendation': 'Perlu intervensi segera'
            })
        
        gap = belanja_pct - project_data.get('peratus_siap', 0)
        if gap > 20:
            risk_score += 30
            anomalies.append({
                'type': 'PROGRESS_GAP',
                'message': f'Jurang belanja-fizikal {gap:.1f}%',
                'recommendation': 'Audit fizikal diperlukan'
            })
        
        if risk_score >= 60:
            risk_level = 'High'
            action = '🚨 Tindakan segera diperlukan'
        elif risk_score >= 30:
            risk_level = 'Medium'
            action = '⚠️ Perlu pemantauan rapi'
        else:
            risk_level = 'Low'
            action = '✅ Teruskan pemantauan'
        
        return {
            'risk_level': risk_level,
            'risk_score': risk_score,
            'anomalies': anomalies,
            'recommended_action': action
        }

def analyze_project(project_data, historical_spending):
    analyzer = ProjectAnalyzer()
    return analyzer.analyze(project_data, historical_spending)
