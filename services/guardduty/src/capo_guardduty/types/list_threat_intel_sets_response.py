"""Generated from Smithy shape ``com.amazonaws.guardduty#ListThreatIntelSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string
    import capo_guardduty.types.threat_intel_set_ids


class ListThreatIntelSetsResponse(TypedDict, closed=True):
    threat_intel_set_ids: NotRequired[
        "capo_guardduty.types.threat_intel_set_ids.ThreatIntelSetIds"
    ]
    """<p>The IDs of the ThreatIntelSet resources.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListThreatIntelSetsResponse:
    out: ListThreatIntelSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("threatIntelSetIds") is not None:
        import capo_guardduty.types.threat_intel_set_ids

        out["threat_intel_set_ids"] = (
            capo_guardduty.types.threat_intel_set_ids._deserialize_json(
                data["threatIntelSetIds"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
