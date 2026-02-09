"""Claude API wrapper with caching and rate limiting."""

import json
import hashlib
from typing import Any

from rich.console import Console

from emea_intel.config import settings

console = Console()

_response_cache: dict[str, Any] = {}


def _cache_key(prompt: str, model: str) -> str:
    return hashlib.sha256(f"{model}:{prompt}".encode()).hexdigest()


def _get_client():
    if not settings.anthropic_api_key:
        console.print("[red]ANTHROPIC_API_KEY not set. Add it to .env or set the environment variable.[/red]")
        return None
    try:
        import anthropic
        return anthropic.Anthropic(api_key=settings.anthropic_api_key)
    except ImportError:
        console.print("[red]anthropic package not installed. Run: pip install anthropic[/red]")
        return None


def call_claude(
    prompt: str,
    model: str | None = None,
    max_tokens: int = 2000,
    use_cache: bool = True,
) -> str | None:
    """Call Claude API and return the text response.

    Args:
        prompt: The user message to send
        model: Model to use (defaults to analysis model from config)
        max_tokens: Max response tokens
        use_cache: Whether to cache responses

    Returns:
        Response text or None if failed
    """
    model = model or settings.claude_model_analysis
    key = _cache_key(prompt, model)

    if use_cache and key in _response_cache:
        return _response_cache[key]

    client = _get_client()
    if not client:
        return None

    try:
        response = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": prompt}],
        )
        text = response.content[0].text

        if use_cache:
            _response_cache[key] = text

        return text

    except Exception as e:
        console.print(f"[red]Claude API error: {e}[/red]")
        return None


def call_claude_json(
    prompt: str,
    model: str | None = None,
    max_tokens: int = 2000,
    use_cache: bool = True,
) -> dict | None:
    """Call Claude API and parse the response as JSON.

    Returns:
        Parsed dict or None if failed
    """
    full_prompt = prompt + "\n\nRespond with valid JSON only, no markdown formatting or code blocks."

    text = call_claude(full_prompt, model=model, max_tokens=max_tokens, use_cache=use_cache)
    if not text:
        return None

    try:
        # Try direct parse
        return json.loads(text)
    except json.JSONDecodeError:
        # Try extracting JSON from markdown code block
        if "```" in text:
            start = text.find("{")
            end = text.rfind("}") + 1
            if start >= 0 and end > start:
                try:
                    return json.loads(text[start:end])
                except json.JSONDecodeError:
                    pass
        console.print("[yellow]Warning: Could not parse Claude response as JSON[/yellow]")
        return None
