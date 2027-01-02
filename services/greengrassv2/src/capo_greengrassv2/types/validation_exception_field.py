"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ValidationExceptionField``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.string


class ValidationExceptionField(TypedDict, closed=True):
    name: "capo_greengrassv2.types.string.String"
    """<p>The name of the exception field.</p>"""
    message: "capo_greengrassv2.types.string.String"
    """<p>The message of the exception field.</p>"""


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
