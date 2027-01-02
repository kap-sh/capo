"""Generated from Smithy shape ``com.amazonaws.detective#NewAsoDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.aso
    import capo_detective.types.is_new_for_entire_account


class NewAsoDetail(TypedDict, closed=True):
    aso: NotRequired["capo_detective.types.aso.Aso"]
    """<p>Details about the new Autonomous System Organization (ASO).</p>"""
    is_new_for_entire_account: (
        "capo_detective.types.is_new_for_entire_account.IsNewForEntireAccount"
    )
    """<p>Checks if the Autonomous System Organization (ASO) is new for the entire account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NewAsoDetail:
    out: NewAsoDetail = {}  # type: ignore[typeddict-item]
    if data.get("Aso") is not None:
        out["aso"] = data["Aso"]
    if data.get("IsNewForEntireAccount") is not None:
        out["is_new_for_entire_account"] = data["IsNewForEntireAccount"]
    else:
        out["is_new_for_entire_account"] = False
    return out
