"""Generated from Smithy shape ``com.amazonaws.datazone#DeploymentProperties``."""

from typing_extensions import NotRequired, TypedDict


class DeploymentProperties(TypedDict, closed=True):
    start_timeout_minutes: NotRequired["int"]
    """<p>The start timeout of the environment blueprint deployment.</p>"""
    end_timeout_minutes: NotRequired["int"]
    """<p>The end timeout of the environment blueprint deployment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeploymentProperties:
    out: DeploymentProperties = {}  # type: ignore[typeddict-item]
    if data.get("startTimeoutMinutes") is not None:
        out["start_timeout_minutes"] = data["startTimeoutMinutes"]
    if data.get("endTimeoutMinutes") is not None:
        out["end_timeout_minutes"] = data["endTimeoutMinutes"]
    return out
