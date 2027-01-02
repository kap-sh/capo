"""Generated from Smithy shape ``com.amazonaws.guardduty#ListThreatEntitySetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string
    import capo_guardduty.types.threat_entity_set_ids


class ListThreatEntitySetsResponse(TypedDict, closed=True):
    threat_entity_set_ids: NotRequired[
        "capo_guardduty.types.threat_entity_set_ids.ThreatEntitySetIds"
    ]
    """<p>The IDs of the threat entity set resources.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListThreatEntitySetsResponse:
    out: ListThreatEntitySetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("threatEntitySetIds") is not None:
        import capo_guardduty.types.threat_entity_set_ids

        out["threat_entity_set_ids"] = (
            capo_guardduty.types.threat_entity_set_ids._deserialize_json(
                data["threatEntitySetIds"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
