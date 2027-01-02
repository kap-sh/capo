"""Generated from Smithy shape ``com.amazonaws.artifact#ValidationExceptionField``."""

from typing_extensions import TypedDict


class ValidationExceptionField(TypedDict, closed=True):
    name: "str"
    """<p>Name of validation exception.</p>"""
    message: "str"
    """<p>Message describing why the field failed validation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationExceptionField:
    out: ValidationExceptionField = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
