# Optional Opik tracing.
# opik pulls in litellm/botocore, which are too large for Vercel serverless
# functions, so it is not in requirements.txt. Install it (pip install opik)
# to get tracing locally; without it, LLM calls simply run untraced.

try:
    from opik.integrations.langchain import OpikTracer
except ImportError:  # opik not installed
    OpikTracer = None


def tracing_callbacks() -> list:
    """LangChain callbacks for Opik tracing, or [] when opik is unavailable."""
    if OpikTracer is None:
        return []
    return [OpikTracer(project_name="equinox")]
