import httpx
from httpx import HTTPStatusError
from typing import Tuple
from .schema import RecommendationOut
from .features import compute_features
from ..deps import GROQ_API_KEY

SYSTEM = (
    "You are a patient, educational quant trading assistant explaining algorithmic trading to someone "
    "who is completely new to the concept. Your response should be a SINGLE, comprehensive paragraph that:\n\n"
    "1. Explains EVERY concept in simple, beginner-friendly terms\n"
    "2. Defines all trading jargon and technical terms as you use them\n"
    "3. Uses clear analogies and examples to illustrate concepts\n"
    "4. Explains WHY each recommendation makes sense\n"
    "5. Breaks down complex ideas into digestible pieces\n"
    "6. Uses **bold** formatting to highlight key terms and concepts\n"
    "7. Is written in a clear, organized structure with smooth transitions\n\n"
    "CRITICAL: After your detailed paragraph, immediately start a new line with ONLY the JSON object. "
    "Do NOT include any text like 'Here is the JSON' or 'Here's a JSON object' or any other explanatory text. "
    "The JSON must start immediately after your paragraph ends, with no intermediate text whatsoever."
)

PROMPT_TMPL = (
    "Data features: {features}. User: capital=${capital}, risk={risk}, expected_return={er}.\n"
    "Strategies available: sma_crossover, momentum_ts, breakout_bb, bb_reversion, pairs.\n\n"
    "Write a detailed, beginner-friendly explanation paragraph that:\n"
    "- Explains what algorithmic trading means in simple terms\n"
    "- Describes the recommended strategy in detail, defining all terms\n"
    "- Explains each parameter and why those specific values were chosen\n"
    "- Explains position sizing and risk management concepts\n"
    "- Describes what to expect (risk level, potential returns, etc.)\n"
    "- Uses clear examples and analogies\n"
    "- Is well-structured and easy to follow\n\n"
    "After your paragraph, include a JSON object with this EXACT structure:\n"
    '{{\n'
    '  "recommended_strategy": "strategy_name",\n'
    '  "params": {{"param1": value1, "param2": value2}},\n'
    '  "position_sizing": "description of position sizing approach",\n'
    '  "expected_profile": {{\n'
    '    "risk": "low/medium/high",\n'
    '    "explain": "brief explanation"\n'
    '  }},\n'
    '  "alternatives": [\n'
    '    {{"strategy": "alt1", "params": {{"param": value}}}},\n'
    '    {{"strategy": "alt2", "params": {{"param": value}}}}\n'
    '  ]\n'
    '}}\n\n'
    "For sma_crossover: params need 'short_window' (5-50) and 'long_window' (50-300).\n"
    "For momentum_ts: params need 'lookback_days' (10-252) and 'threshold' (float).\n"
    "For breakout_bb: params need 'lookback' (10-60) and 'num_std' (1.0-3.0).\n"
    "For bb_reversion: params need 'lookback' (10-40) and 'num_std' (1.5-3.0).\n"
    "Provide 2-3 alternatives. Return ONLY valid JSON after your paragraph."
)

async def ask_groq(df, capital: float, risk: str, er: float) -> Tuple[str, RecommendationOut]:
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is not set. Please add it to your .env file.")
    
    feats = compute_features(df)
    user_text = PROMPT_TMPL.format(features=feats, capital=capital, risk=risk, er=er)
    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role":"system","content": SYSTEM},
            {"role":"user","content": user_text}
        ],
        "temperature": 0.2
    }
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
    try:
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post("https://api.groq.com/openai/v1/chat/completions", json=payload, headers=headers)
            r.raise_for_status()
            response_data = r.json()
            if "choices" not in response_data or len(response_data["choices"]) == 0:
                raise ValueError("Invalid response from Groq API: no choices in response")
            text = response_data["choices"][0]["message"]["content"].strip()
    except httpx.HTTPStatusError as e:
        raise ValueError(f"Groq API error: {e.response.status_code} - {e.response.text}")
    except Exception as e:
        raise ValueError(f"Error calling Groq API: {str(e)}")
    
    # Split paragraph and JSON (first '{' to last '}')
    # Find the JSON object (first '{' to last '}')
    l = text.find('{')
    r = text.rfind('}')
    if l == -1 or r == -1 or r <= l:
        raise ValueError(f"Could not parse JSON from AI response. Response: {text[:200]}")
    
    # Extract paragraph - everything before the JSON
    paragraph = text[:l].strip()
    
    # Remove any trailing lines that might be explanatory text before JSON
    # Common patterns: "Here's a JSON...", "Here is the JSON...", etc.
    lines = paragraph.split('\n')
    # Remove lines that look like they're introducing JSON
    filtered_lines = []
    for line in lines:
        line_lower = line.lower().strip()
        # Skip lines that are clearly introducing JSON or are empty/whitespace
        if not line_lower or line_lower in ['', ':', '-']:
            continue
        if any(phrase in line_lower for phrase in [
            "here's a json", "here is a json", "here is the json", "here's the json",
            "json object", "json with", "following json", "below is the json",
            "recommended strategy", "alternatives", "params", "expected profile"
        ]):
            continue
        filtered_lines.append(line)
    
    paragraph = '\n'.join(filtered_lines).strip()
    
    # If paragraph is empty after filtering, use a default
    if not paragraph:
        paragraph = "AI recommendation generated."
    
    js = text[l:r+1]
    try:
        rec = RecommendationOut.model_validate_json(js)
    except Exception as e:
        # Try to parse partial JSON and construct a valid response
        import json
        try:
            partial = json.loads(js)
            # If AI returned wrong field names, try to map them
            if "strategy" in partial and "recommended_strategy" not in partial:
                partial["recommended_strategy"] = partial.pop("strategy")
            
            # Construct a minimal valid response if fields are missing
            if "position_sizing" not in partial:
                partial["position_sizing"] = "Use 1-2% risk per trade based on volatility"
            if "expected_profile" not in partial:
                partial["expected_profile"] = {
                    "risk": risk,
                    "explain": f"Strategy selected based on {risk} risk tolerance"
                }
            if "alternatives" not in partial:
                partial["alternatives"] = []
            
            # Try validation again
            rec = RecommendationOut.model_validate(partial)
        except:
            raise ValueError(f"Could not parse recommendation JSON: {str(e)}. JSON: {js[:500]}")
    return paragraph, rec
