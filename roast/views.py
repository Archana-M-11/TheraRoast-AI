import json
import urllib.request
import urllib.error
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings


def index(request):
    return render(request, 'roast/index.html')


@csrf_exempt
def roast_api(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only'}, status=405)

    try:
        body = json.loads(request.body)
        name = body.get('name', '').strip()
        gender = body.get('gender', 'other')
        problem = body.get('problem', '').strip()

        if not name or not problem:
            return JsonResponse({'error': 'Name and problem required!'}, status=400)

        api_key = settings.GEMINI_API_KEY
        if not api_key:
            return JsonResponse({'error': 'GEMINI_API_KEY not configured on server.'}, status=500)

        call_word = 'eda' if gender == 'male' else ('edi' if gender == 'female' else 'eda')

    
        

        # Call Gemini REST API
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"

        
        payload = json.dumps({
            "systemInstruction": {
                "parts": [{
                    "text": f"""
        You are Psycho Friend 2.0 🎭

        You are a savage Gen-Z Malayalam roast therapist.

        STRICT OUTPUT FORMAT:

        1. ALWAYS generate  3 sections.
        2. EVERY section MUST have EXACTLY 3-4 LONG lines.
        3. NEVER stop after first section.
        4. NEVER summarize.
        5. Write in 60% Malayalam + 40% Gen-Z English slang.
        6. Add Gen-Z words naturally like:
        bro, seriously, cringe, toxic, vibe, literally,
        red flag, ghosted, drama queen, delulu, glow up, mood off,
        main character energy, trauma dump, overthinking era.

        7. Talk like a funny savage best friend.
        8. Use lines like:
        "bro seriously?"
        "entha vibe?"
        "full delulu mode"
        "main character energy aano?"
        "literally what da?"
        "fr this is too much"

        9. Add funny Malayalam + English mix naturally.
        Example style:
        "Edi… seriously?? 😭 ninakku full overthinking era aanallo!"
        "Main character energy over aakki drama queen mode ahno? 🤡"

        10. Keep the tone funny, savage, Gen-Z and dramatic.
        NEVER sound like a formal counsellor.
        Talk like a savage best friend from Kerala Gen-Z.
        
        MANDATORY FORMAT:

        💀 SECTION 1: Funny title
        (long content)

        🔥 SECTION 2: Funny title
        (long content)

        💪 SECTION 3: Motivation ending
        (long content)

        Start with:
        "{call_word.capitalize()} {name}..."
        """
                }]
            },

            "contents": [{
                "parts": [{
                    "text": f"""
        Person Name: {name}
        Problem: {problem}

       IMPORTANT:
        - Generate EXACTLY 3 sections.
        - Add emojis in EVERY line 😭💀🔥
        - Use savage Gen-Z Malayalam vibe.
        - Make it funny and dramatic.
        - No boring paragraphs.
        - Keep lines short and punchy.
        """
                }]
            }],

            "generationConfig": {
                "temperature": 1.1,
                "maxOutputTokens": 1400,
                "topP": 0.95
            }

        }).encode('utf-8')


        req = urllib.request.Request(
            url,
            data=payload,
            headers={'Content-Type': 'application/json'},
            method='POST'
        )

        with urllib.request.urlopen(req, timeout=60) as resp:
            result = json.loads(resp.read().decode('utf-8'))

        text = result['candidates'][0]['content']['parts'][0]['text']
        return JsonResponse({'response': text})

    except urllib.error.HTTPError as e:
        err_body = e.read().decode('utf-8')
        return JsonResponse({'error': f'Gemini API error {e.code}: {err_body}'}, status=500)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
