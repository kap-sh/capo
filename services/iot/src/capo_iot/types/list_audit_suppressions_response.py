"""Generated from Smithy shape ``com.amazonaws.iot#ListAuditSuppressionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_suppression_list
    import capo_iot.types.next_token


class ListAuditSuppressionsResponse(TypedDict, closed=True):
    suppressions: NotRequired[
        "capo_iot.types.audit_suppression_list.AuditSuppressionList"
    ]
    """<p> List of audit suppressions. </p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p> A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAuditSuppressionsResponse:
    out: ListAuditSuppressionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("suppressions") is not None:
        import capo_iot.types.audit_suppression_list

        out["suppressions"] = capo_iot.types.audit_suppression_list._deserialize_json(
            data["suppressions"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
