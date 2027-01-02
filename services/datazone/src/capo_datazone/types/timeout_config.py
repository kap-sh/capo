"""Generated from Smithy shape ``com.amazonaws.datazone#TimeoutConfig``."""

from typing_extensions import NotRequired, TypedDict


class TimeoutConfig(TypedDict, closed=True):
    run_timeout_in_minutes: NotRequired["int"]
    """<p>The timeout for the notebook run, in minutes. The minimum value is 60 minutes (1 hour), the maximum value is 1440 minutes (24 hours), and the default value is 720 minutes (12 hours).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TimeoutConfig) -> dict:
    out: dict = {}
    if "run_timeout_in_minutes" in value:
        out["runTimeoutInMinutes"] = value["run_timeout_in_minutes"]
    return out


def _deserialize_json(data: dict) -> TimeoutConfig:
    out: TimeoutConfig = {}  # type: ignore[typeddict-item]
    if data.get("runTimeoutInMinutes") is not None:
        out["run_timeout_in_minutes"] = data["runTimeoutInMinutes"]
    return out
