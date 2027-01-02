"""Generated from Smithy shape ``com.amazonaws.guardduty#ListDetectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.detector_ids
    import capo_guardduty.types.string


class ListDetectorsResponse(TypedDict, closed=True):
    detector_ids: NotRequired["capo_guardduty.types.detector_ids.DetectorIds"]
    """<p>A list of detector IDs.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDetectorsResponse:
    out: ListDetectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("detectorIds") is not None:
        import capo_guardduty.types.detector_ids

        out["detector_ids"] = capo_guardduty.types.detector_ids._deserialize_json(
            data["detectorIds"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
