"""Generated from Smithy shape ``com.amazonaws.guardduty#ListFindingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.finding_ids
    import capo_guardduty.types.string


class ListFindingsResponse(TypedDict, closed=True):
    finding_ids: NotRequired["capo_guardduty.types.finding_ids.FindingIds"]
    """<p>The IDs of the findings that you're listing.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFindingsResponse:
    out: ListFindingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("findingIds") is not None:
        import capo_guardduty.types.finding_ids

        out["finding_ids"] = capo_guardduty.types.finding_ids._deserialize_json(
            data["findingIds"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
