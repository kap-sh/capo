"""Generated from Smithy shape ``com.amazonaws.arczonalshift#CancelPracticeRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.zonal_shift_id


class CancelPracticeRunRequest(TypedDict, closed=True):
    zonal_shift_id: "capo_arc_zonal_shift.types.zonal_shift_id.ZonalShiftId"
    """<p>The identifier of a practice run zonal shift in Amazon Application Recovery Controller that you want to cancel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelPracticeRunRequest) -> dict:
    out: dict = {}
    return out
