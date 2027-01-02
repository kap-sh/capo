"""Generated from Smithy shape ``com.amazonaws.lakeformation#ErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.description_string
    import capo_lakeformation.types.name_string


class ErrorDetail(TypedDict, closed=True):
    error_code: NotRequired["capo_lakeformation.types.name_string.NameString"]
    """<p>The code associated with this error.</p>"""
    error_message: NotRequired[
        "capo_lakeformation.types.description_string.DescriptionString"
    ]
    """<p>A message describing the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetail:
    out: ErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
