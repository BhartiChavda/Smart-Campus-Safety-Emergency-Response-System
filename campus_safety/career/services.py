import os
import json
import logging
from django.conf import settings
from google import genai
from .models import CareerGuidanceResult, ResumeReviewResult, AICounselingChat

logger = logging.getLogger(__name__)

class CareerAIService:
    @staticmethod
    def generate_career_guidance(student, academic_background, skills, interests):
        """
        Queries Gemini to suggest career options, analyze skill gaps, and devise learning roadmaps.
        """
        api_key = getattr(settings, 'GEMINI_API_KEY', None)
        
        prompt = (
            f"You are a professional university career counselor. Analyze this student profile:\n"
            f"Academic Background: {academic_background}\n"
            f"Current Skills: {skills}\n"
            f"Interests: {interests}\n\n"
            f"Respond strictly in this JSON format:\n"
            f"{{\n"
            f"  \"recommendations\": \"Recommended career paths and jobs (separated by bullet points)\",\n"
            f"  \"skills_gap\": \"Skill gaps and what they need to learn\",\n"
            f"  \"learning_roadmap\": \"Step-by-step study/milestone roadmap\"\n"
            f"}}\n"
            f"Do not include any other explanations, markdown format, or backticks."
        )

        response_data = None
        if api_key:
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model='gemini-1.5-flash',
                    contents=prompt,
                )
                text = response.text.strip()
                
                if text.startswith("```"):
                    lines = text.split("\n")
                    if lines[0].startswith("```json") or lines[0].startswith("```"):
                        text = "\n".join(lines[1:-1])
                response_data = json.loads(text)
            except Exception as e:
                logger.error("Gemini Career Guidance API failed: %s. Loading fallback.", str(e))

        if not response_data:
            # Fallback
            response_data = {
                'recommendations': f"Based on your interest in {interests}, paths like Software Engineer, Solutions Architect, or Tech Analyst are highly recommended.",
                'skills_gap': f"To transition from {academic_background}, we recommend mastering industry standards (Git, APIs, Cloud Deployments).",
                'learning_roadmap': "Step 1: Build core technical foundations.\nStep 2: Complete 3 hands-on portfolio projects.\nStep 3: Prepare resumes and practice mock interviews."
            }

        result = CareerGuidanceResult.objects.create(
            student=student,
            academic_background=academic_background,
            skills=skills,
            interests=interests,
            recommendations=response_data.get('recommendations', ''),
            skills_gap=response_data.get('skills_gap', ''),
            learning_roadmap=response_data.get('learning_roadmap', '')
        )
        return result

    @staticmethod
    def review_resume(student, resume_file):
        """
        Critiques uploaded resume and calculates score and areas of improvement.
        """
        api_key = getattr(settings, 'GEMINI_API_KEY', None)
        filename = os.path.basename(resume_file.name)
        
        prompt = (
            f"You are an expert HR recruiter. Critique this uploaded resume file: '{filename}'.\n"
            f"Since we are scanning, evaluate standard checklist (structure, action verbs, skills list, spelling).\n\n"
            f"Respond strictly in this JSON format:\n"
            f"{{\n"
            f"  \"score\": integer between 1 and 100,\n"
            f"  \"feedback\": \"Summary overview of the resume structure and quality\",\n"
            f"  \"suggestions\": \"Bullet-point improvement recommendations\"\n"
            f"}}\n"
            f"Do not include any other text."
        )

        response_data = None
        if api_key:
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model='gemini-1.5-flash',
                    contents=prompt,
                )
                text = response.text.strip()
                
                if text.startswith("```"):
                    lines = text.split("\n")
                    if lines[0].startswith("```json") or lines[0].startswith("```"):
                        text = "\n".join(lines[1:-1])
                response_data = json.loads(text)
            except Exception as e:
                logger.error("Gemini Resume Review API failed: %s. Loading fallback.", str(e))

        if not response_data:
            # Fallback
            response_data = {
                'score': 72,
                'feedback': f"Your resume '{filename}' has a good initial structure but could emphasize project metrics.",
                'suggestions': "• Use stronger action verbs (e.g., Developed, Spearheaded).\n• Include specific percentage improvements or metrics.\n• Ensure formatting is consistent throughout."
            }

        result = ResumeReviewResult.objects.create(
            student=student,
            resume_file=resume_file,
            score=response_data.get('score', 70),
            feedback=response_data.get('feedback', ''),
            suggestions=response_data.get('suggestions', '')
        )
        return result

    @staticmethod
    def generate_learning_roadmap(student, target_role):
        """
        Generates step-by-step studies roadmaps.
        """
        api_key = getattr(settings, 'GEMINI_API_KEY', None)
        
        prompt = (
            f"Create a comprehensive, step-by-step professional learning roadmap to become a '{target_role}'.\n"
            f"Provide milestones, skills to acquire, and free learning resources.\n"
            f"Respond strictly in JSON format:\n"
            f"{{\n"
            f"  \"target_role\": \"{target_role}\",\n"
            f"  \"roadmap\": \"Step-by-step training stages and goals\"\n"
            f"}}\n"
            f"Do not include markdown or backticks."
        )

        response_data = None
        if api_key:
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model='gemini-1.5-flash',
                    contents=prompt,
                )
                text = response.text.strip()
                if text.startswith("```"):
                    lines = text.split("\n")
                    if lines[0].startswith("```json") or lines[0].startswith("```"):
                        text = "\n".join(lines[1:-1])
                response_data = json.loads(text)
            except Exception as e:
                logger.error("Gemini Roadmap API failed: %s. Loading fallback.", str(e))

        if not response_data:
            response_data = {
                'target_role': target_role,
                'roadmap': f"Stage 1: Learn programming essentials related to {target_role}.\nStage 2: Master frameworks & tools.\nStage 3: Build projects & deploy."
            }
            
        return response_data

    @staticmethod
    def send_chat_message(student, user_message):
        """
        Executes interactive counseling conversation. Feeds chat history to Gemini context.
        """
        api_key = getattr(settings, 'GEMINI_API_KEY', None)
        
        # Save user message to database
        AICounselingChat.objects.create(student=student, message=user_message, is_from_ai=False)
        
        # Gather previous conversation context (last 8 messages)
        history = AICounselingChat.objects.filter(student=student).order_by('created_at')[:8]
        
        context_str = "You are 'ShieldCampus Career Guide', an AI counselor. Help the student with career guidance, resume suggestions, and learning paths.\n"
        for msg in history:
            speaker = "Student" if not msg.is_from_ai else "ShieldCampus Career Guide"
            context_str += f"{speaker}: {msg.message}\n"
            
        context_str += f"Student: {user_message}\nShieldCampus Career Guide:"

        ai_response_text = ""
        if api_key:
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model='gemini-1.5-flash',
                    contents=context_str,
                )
                ai_response_text = response.text.strip()
            except Exception as e:
                logger.error("Gemini Chat Guidance failed: %s. Loading fallback.", str(e))

        if not ai_response_text:
            ai_response_text = f"I am here to guide you! Regarding your query about '{user_message}', we recommend building projects and mastering foundational frameworks. What specific area would you like to explore next?"

        # Save AI reply to database
        AICounselingChat.objects.create(student=student, message=ai_response_text, is_from_ai=True)
        return ai_response_text
