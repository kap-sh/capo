"""Generated from Smithy shape ``com.amazonaws.drs#ValidationExceptionField``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.large_bounded_string


class ValidationExceptionField(TypedDict, closed=True):
    name: NotRequired["capo_drs.types.large_bounded_string.LargeBoundedString"]
    """<p>Validate exception field name.</p>"""
    message: NotRequired["capo_drs.types.large_bounded_string.LargeBoundedString"]
    """<p>Validate exception field message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationExceptionField:
    out: ValidationExceptionField = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
