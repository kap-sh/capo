"""Generated from Smithy shape ``com.amazonaws.iot#ListScheduledAuditsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.scheduled_audit_metadata_list


class ListScheduledAuditsResponse(TypedDict, closed=True):
    scheduled_audits: NotRequired[
        "capo_iot.types.scheduled_audit_metadata_list.ScheduledAuditMetadataList"
    ]
    """<p>The list of scheduled audits.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListScheduledAuditsResponse:
    out: ListScheduledAuditsResponse = {}  # type: ignore[typeddict-item]
    if data.get("scheduledAudits") is not None:
        import capo_iot.types.scheduled_audit_metadata_list

        out["scheduled_audits"] = (
            capo_iot.types.scheduled_audit_metadata_list._deserialize_json(
                data["scheduledAudits"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
