"""Generated from Smithy shape ``com.amazonaws.securityir#ListCasesItem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_security_ir.types.case_arn
    import capo_security_ir.types.case_id
    import capo_security_ir.types.case_status
    import capo_security_ir.types.case_title
    import capo_security_ir.types.engagement_type
    import capo_security_ir.types.pending_action
    import capo_security_ir.types.resolver_type


class ListCasesItem(TypedDict, closed=True):
    case_id: "capo_security_ir.types.case_id.CaseId"
    """<p/>"""
    last_updated_date: NotRequired["datetime.datetime"]
    """<p/>"""
    title: NotRequired["capo_security_ir.types.case_title.CaseTitle"]
    """<p/>"""
    case_arn: NotRequired["capo_security_ir.types.case_arn.CaseArn"]
    """<p/>"""
    engagement_type: NotRequired[
        "capo_security_ir.types.engagement_type.EngagementType"
    ]
    """<p/>"""
    case_status: NotRequired["capo_security_ir.types.case_status.CaseStatus"]
    """<p/>"""
    created_date: NotRequired["datetime.datetime"]
    """<p/>"""
    closed_date: NotRequired["datetime.datetime"]
    """<p/>"""
    resolver_type: NotRequired["capo_security_ir.types.resolver_type.ResolverType"]
    """<p/>"""
    pending_action: NotRequired["capo_security_ir.types.pending_action.PendingAction"]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCasesItem:
    out: ListCasesItem = {}  # type: ignore[typeddict-item]
    if data.get("caseId") is not None:
        out["case_id"] = data["caseId"]
    else:
        out["case_id"] = ""
    if data.get("lastUpdatedDate") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["last_updated_date"] = (
            capo_security_ir.types._prelude.timestamp._deserialize_json(
                data["lastUpdatedDate"]
            )
        )
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("caseArn") is not None:
        out["case_arn"] = data["caseArn"]
    if data.get("engagementType") is not None:
        import capo_security_ir.types.engagement_type

        out["engagement_type"] = (
            capo_security_ir.types.engagement_type._deserialize_json(
                data["engagementType"]
            )
        )
    if data.get("caseStatus") is not None:
        import capo_security_ir.types.case_status

        out["case_status"] = capo_security_ir.types.case_status._deserialize_json(
            data["caseStatus"]
        )
    if data.get("createdDate") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["created_date"] = (
            capo_security_ir.types._prelude.timestamp._deserialize_json(
                data["createdDate"]
            )
        )
    if data.get("closedDate") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["closed_date"] = (
            capo_security_ir.types._prelude.timestamp._deserialize_json(
                data["closedDate"]
            )
        )
    if data.get("resolverType") is not None:
        import capo_security_ir.types.resolver_type

        out["resolver_type"] = capo_security_ir.types.resolver_type._deserialize_json(
            data["resolverType"]
        )
    if data.get("pendingAction") is not None:
        import capo_security_ir.types.pending_action

        out["pending_action"] = capo_security_ir.types.pending_action._deserialize_json(
            data["pendingAction"]
        )
    return out


def _redact_sensitive(value: ListCasesItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    return out
