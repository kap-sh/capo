"""Generated from Smithy shape ``com.amazonaws.guardduty#ListIPSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.ip_set_ids
    import capo_guardduty.types.string


class ListIPSetsResponse(TypedDict, closed=True):
    ip_set_ids: NotRequired["capo_guardduty.types.ip_set_ids.IpSetIds"]
    """<p>The IDs of the IPSet resources.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIPSetsResponse:
    out: ListIPSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ipSetIds") is not None:
        import capo_guardduty.types.ip_set_ids

        out["ip_set_ids"] = capo_guardduty.types.ip_set_ids._deserialize_json(
            data["ipSetIds"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
