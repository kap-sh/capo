"""Generated from Smithy shape ``com.amazonaws.connectcases#GetCaseAuditEventsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.audit_events_list
    import capo_connectcases.types.next_token


class GetCaseAuditEventsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connectcases.types.next_token.NextToken"]
    """<p>The token for the next set of results. This is null if there are no more results to return.</p>"""
    audit_events: "capo_connectcases.types.audit_events_list.AuditEventsList"
    """<p>A list of case audits where each represents a particular edit of the case.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCaseAuditEventsResponse:
    out: GetCaseAuditEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("auditEvents") is not None:
        import capo_connectcases.types.audit_events_list

        out["audit_events"] = (
            capo_connectcases.types.audit_events_list._deserialize_json(
                data["auditEvents"]
            )
        )
    else:
        out["audit_events"] = []
    return out


def _redact_sensitive(value: GetCaseAuditEventsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "audit_events" in value:
        import capo_connectcases.types.audit_events_list

        out["audit_events"] = (
            capo_connectcases.types.audit_events_list._redact_sensitive(
                value["audit_events"]
            )
        )
    return out
