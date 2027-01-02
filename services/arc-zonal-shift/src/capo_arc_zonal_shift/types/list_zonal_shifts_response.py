"""Generated from Smithy shape ``com.amazonaws.arczonalshift#ListZonalShiftsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_arc_zonal_shift.types.zonal_shift_summaries


class ListZonalShiftsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_arc_zonal_shift.types.zonal_shift_summaries.ZonalShiftSummaries"
    ]
    """<p>The items in the response list.</p>"""
    next_token: NotRequired["str"]
    """<p>Specifies that you want to receive the next page of results. Valid only if you received a <code>nextToken</code> response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's <code>nextToken</code> response to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListZonalShiftsResponse:
    out: ListZonalShiftsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_arc_zonal_shift.types.zonal_shift_summaries

        out["items"] = (
            capo_arc_zonal_shift.types.zonal_shift_summaries._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
