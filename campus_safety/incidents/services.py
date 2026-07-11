import os
import json
import logging
from django.conf import settings
from google import genai
from .models import IncidentAIAnalysis
from .constants import SEV_LOW, SEV_MEDIUM, SEV_HIGH, SEV_CRITICAL

logger = logging.getLogger(__name__)

class IncidentAIService:
    @staticmethod
    def analyze_incident(incident):
        """
        Sends the incident description to the Google Gemini API to calculate safety risk,
        triage recommendations, emergency score, and security precautions.
        """
        api_key = getattr(settings, 'GEMINI_API_KEY', None)
        
        prompt = (
            f"You are a campus safety dispatch assistant. Analyze this incident report:\n"
            f"Title: {incident.title}\n"
            f"Category: {incident.category}\n"
            f"Description: {incident.description}\n"
            f"Location: {incident.location}\n\n"
            f"Respond strictly with a JSON object in this format:\n"
            f"{{\n"
            f"  \"risk_level\": \"Low\" or \"Medium\" or \"High\" or \"Critical\",\n"
            f"  \"recommended_action\": \"Specific triage instructions for security dispatchers\",\n"
            f"  \"emergency_score\": 1 to 10 integer rating,\n"
            f"  \"suggestions\": \"Precautions or advice for students nearby\"\n"
            f"}}\n"
            f"Do not include any other explanations, formatting, or markdown backticks."
        )

        raw_text = ""
        analysis_data = None

        if api_key:
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model='gemini-1.5-flash',
                    contents=prompt,
                )
                raw_text = response.text.strip()
                
                # Sanitize markdown code blocks if the model returned them
                if raw_text.startswith("```"):
                    lines = raw_text.split("\n")
                    if lines[0].startswith("```json"):
                        raw_text = "\n".join(lines[1:-1])
                    elif lines[0].startswith("```"):
                        raw_text = "\n".join(lines[1:-1])
                        
                analysis_data = json.loads(raw_text)
            except Exception as e:
                logger.error("Gemini API Incident Analysis failed: %s. Initiating local fallback.", str(e))
        
        # Rule-based local fallback if Gemini call failed or key is missing
        if not analysis_data:
            analysis_data = IncidentAIService._local_fallback_analysis(incident)
            raw_text = f"Local Fallback: {json.dumps(analysis_data)}"

        try:
            # Save analysis results
            analysis = IncidentAIAnalysis.objects.create(
                incident=incident,
                risk_level=analysis_data.get('risk_level', SEV_LOW),
                recommended_action=analysis_data.get('recommended_action', 'Dispatched patrol officers to inspect location.'),
                emergency_score=analysis_data.get('emergency_score', 3),
                suggestions=analysis_data.get('suggestions', 'Keep clear of the area until security arrives.'),
                raw_response=raw_text
            )
            
            # Sync incident severity with AI assessment
            incident.severity = analysis.risk_level
            incident.save()
            
            # If critical or high risk, auto-alert security staff
            if analysis.risk_level in [SEV_HIGH, SEV_CRITICAL]:
                IncidentAIService._alert_emergency_responders(incident, analysis)
                
            return analysis
        except Exception as e:
            logger.error("Failed to save Incident AI Analysis model: %s", str(e))
            return None

    @staticmethod
    def _local_fallback_analysis(incident):
        """
        Calculates simple keyword-based safety classification.
        """
        desc = incident.description.lower()
        title = incident.title.lower()
        content = f"{title} {desc}"

        # Risk classification checks
        if any(w in content for w in ['fire', 'smoke', 'weapon', 'gun', 'knife', 'kill', 'bomb', 'stroke', 'heart attack']):
            risk = SEV_CRITICAL
            score = 9
            action = "Dispatch immediate emergency rescue team, police, or medical services."
            sugg = "Evacuate the area immediately. Stay safe and call emergency services."
        elif any(w in content for w in ['fight', 'bully', 'harass', 'steal', 'theft', 'broke', 'injury', 'accident', 'bleed']):
            risk = SEV_HIGH
            score = 7
            action = "Notify security patrollers to respond to the scene immediately."
            sugg = "Avoid verbal or physical confrontation. Report your location."
        elif any(w in content for w in ['suspicious', 'stalk', 'lost', 'damage', 'vandalism']):
            risk = SEV_MEDIUM
            score = 5
            action = "Log incident and schedule patrol check at details location."
            sugg = "Remain alert. Do not walk alone near this area."
        else:
            risk = SEV_LOW
            score = 2
            action = "Log incident. Review at next safety status checks."
            sugg = "Report any updates if conditions change."

        return {
            'risk_level': risk,
            'recommended_action': action,
            'emergency_score': score,
            'suggestions': sugg
        }

    @staticmethod
    def _alert_emergency_responders(incident, analysis):
        """
        Alerts safety managers and security personnel for critical risks.
        """
        from notifications.services import NotificationService
        from notifications.constants import NOTIF_TYPE_INCIDENT
        from django.contrib.auth import get_user_model
        
        User = get_user_model()
        staff = User.objects.filter(role__in=['security', 'admin'])
        
        for user in staff:
            NotificationService.notify_user(
                user=user,
                title=f"CRITICAL INCIDENT: {incident.title}",
                message=f"AI Risk Triage: {analysis.risk_level}. Recommended Action: {analysis.recommended_action}",
                notif_type=NOTIF_TYPE_INCIDENT,
                data={'incident_id': incident.id, 'score': analysis.emergency_score}
            )
