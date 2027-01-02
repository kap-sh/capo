"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateFilterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.filter_name


class CreateFilterResponse(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.filter_name.FilterName"]
    """<p>The name of the successfully created filter.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateFilterResponse:
    out: CreateFilterResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
