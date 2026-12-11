import os
from openai import OpenAI

def local_review(code):
    """Basic offline review used when no API key is configured."""
    issues = []
    lines = code.splitlines()
    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if "print(" in stripped:
            issues.append({"severity": "info", "line": number, "message": "Debug print statement found. Remove or replace it with structured logging if unnecessary."})
        if "except:" in stripped:
            issues.append({"severity": "warning", "line": number, "message": "Bare except catches every exception. Catch specific exception types."})
        if "eval(" in stripped or "exec(" in stripped:
            issues.append({"severity": "critical", "line": number, "message": "Dynamic code execution can be dangerous when input is untrusted."})
        if len(line) > 120:
            issues.append({"severity": "info", "line": number, "message": "Long line. Consider splitting it for readability."})
    summary = f"Offline review completed. Checked {len(lines)} lines and found {len(issues)} potential issue(s)."
    suggestions = [
        "Use meaningful variable and function names.",
        "Validate external input before processing it.",
        "Add tests for normal, boundary, and error cases.",
        "Keep functions focused on one responsibility."
    ]
    return {"summary": summary, "score": max(40, 100 - 10 * sum(i["severity"] in ("critical", "warning") for i in issues)),
            "issues": issues, "suggestions": suggestions,
            "improved_code": "Add an OPENAI_API_KEY to .env to enable AI-generated code improvements."}

def review_code(code, filename="source"):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return local_review(code)
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            temperature=0.2,
            messages=[
                {"role": "system", "content": (
                    "You are a careful senior software engineer performing a code review. "
                    "Return valid JSON only with keys: summary (string), score (integer 0-100), "
                    "issues (array of objects with severity, line, message), suggestions (array of strings), "
                    "improved_code (string). Do not claim code was executed. Identify correctness, "
                    "readability, performance, maintainability, and security concerns. Keep line numbers approximate."
                )},
                {"role": "user", "content": f"Review this file: {filename}\n\n```text\n{code[:30000]}\n```"}
            ]
        )
        import json
        content = response.choices[0].message.content or "{}"
        content = content.strip()
        if content.startswith("```"):
            content = content.split("\n", 1)[1].rsplit("```", 1)[0]
        data = json.loads(content)
        return {
            "summary": str(data.get("summary", "Review completed")),
            "score": max(0, min(100, int(data.get("score", 0)))),
            "issues": data.get("issues", []),
            "suggestions": data.get("suggestions", []),
            "improved_code": str(data.get("improved_code", ""))
        }
    except Exception as exc:
        fallback = local_review(code)
        fallback["summary"] = "AI review was unavailable; showing a basic offline review. " + fallback["summary"]
        fallback["suggestions"].append("Check your API key, internet connection, and OpenAI model access.")
        return fallback
