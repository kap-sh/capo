"""Generated from Smithy shape ``com.amazonaws.securityagent#VerificationScriptEnvVar``."""

from typing_extensions import NotRequired, TypedDict


class VerificationScriptEnvVar(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the environment variable.</p>"""
    value: NotRequired["str"]
    """<p>The value of the environment variable.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VerificationScriptEnvVar:
    out: VerificationScriptEnvVar = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
