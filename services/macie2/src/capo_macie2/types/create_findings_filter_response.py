"""Generated from Smithy shape ``com.amazonaws.macie2#CreateFindingsFilterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class CreateFindingsFilterResponse(TypedDict, closed=True):
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the filter that was created.</p>"""
    id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the filter that was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFindingsFilterResponse:
    out: CreateFindingsFilterResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
