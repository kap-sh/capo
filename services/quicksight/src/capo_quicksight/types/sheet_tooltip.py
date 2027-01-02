"""Generated from Smithy shape ``com.amazonaws.quicksight#SheetTooltip``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.short_restrictive_resource_id


class SheetTooltip(TypedDict, closed=True):
    sheet_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The sheet ID of the tooltip sheet that is used by the tooltip.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SheetTooltip) -> dict:
    out: dict = {}
    if "sheet_id" in value:
        out["SheetId"] = value["sheet_id"]
    return out


def _deserialize_json(data: dict) -> SheetTooltip:
    out: SheetTooltip = {}  # type: ignore[typeddict-item]
    if data.get("SheetId") is not None:
        out["sheet_id"] = data["SheetId"]
    return out
