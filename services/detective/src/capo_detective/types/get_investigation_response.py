"""Generated from Smithy shape ``com.amazonaws.detective#GetInvestigationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.entity_arn
    import capo_detective.types.entity_type
    import capo_detective.types.graph_arn
    import capo_detective.types.investigation_id
    import capo_detective.types.severity
    import capo_detective.types.state
    import capo_detective.types.status
    import capo_detective.types.timestamp


class GetInvestigationResponse(TypedDict, closed=True):
    graph_arn: NotRequired["capo_detective.types.graph_arn.GraphArn"]
    """<p>The Amazon Resource Name (ARN) of the behavior graph.</p>"""
    investigation_id: NotRequired[
        "capo_detective.types.investigation_id.InvestigationId"
    ]
    """<p>The investigation ID of the investigation report.</p>"""
    entity_arn: NotRequired["capo_detective.types.entity_arn.EntityArn"]
    """<p>The unique Amazon Resource Name (ARN). Detective supports IAM user ARNs and IAM role ARNs.</p>"""
    entity_type: NotRequired["capo_detective.types.entity_type.EntityType"]
    """<p>Type of entity. For example, Amazon Web Services accounts, such as an IAM user and/or IAM role.</p>"""
    created_time: NotRequired["capo_detective.types.timestamp.Timestamp"]
    """<p>The creation time of the investigation report in UTC time stamp format.</p>"""
    scope_start_time: NotRequired["capo_detective.types.timestamp.Timestamp"]
    """<p>The start date and time used to set the scope time within which you want to generate the investigation report. The value is an UTC ISO8601 formatted string. For example, <code>2021-08-18T16:35:56.284Z</code>.</p>"""
    scope_end_time: NotRequired["capo_detective.types.timestamp.Timestamp"]
    """<p>The data and time when the investigation began. The value is an UTC ISO8601 formatted string. For example, <code>2021-08-18T16:35:56.284Z</code>.</p>"""
    status: NotRequired["capo_detective.types.status.Status"]
    """<p>The status based on the completion status of the investigation.</p>"""
    severity: NotRequired["capo_detective.types.severity.Severity"]
    """<p>The severity assigned is based on the likelihood and impact of the indicators of compromise discovered in the investigation.</p>"""
    state: NotRequired["capo_detective.types.state.State"]
    """<p>The current state of the investigation. An archived investigation indicates that you have completed reviewing the investigation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInvestigationResponse:
    out: GetInvestigationResponse = {}  # type: ignore[typeddict-item]
    if data.get("GraphArn") is not None:
        out["graph_arn"] = data["GraphArn"]
    if data.get("InvestigationId") is not None:
        out["investigation_id"] = data["InvestigationId"]
    if data.get("EntityArn") is not None:
        out["entity_arn"] = data["EntityArn"]
    if data.get("EntityType") is not None:
        import capo_detective.types.entity_type

        out["entity_type"] = capo_detective.types.entity_type._deserialize_json(
            data["EntityType"]
        )
    if data.get("CreatedTime") is not None:
        import capo_detective.types.timestamp

        out["created_time"] = capo_detective.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("ScopeStartTime") is not None:
        import capo_detective.types.timestamp

        out["scope_start_time"] = capo_detective.types.timestamp._deserialize_json(
            data["ScopeStartTime"]
        )
    if data.get("ScopeEndTime") is not None:
        import capo_detective.types.timestamp

        out["scope_end_time"] = capo_detective.types.timestamp._deserialize_json(
            data["ScopeEndTime"]
        )
    if data.get("Status") is not None:
        import capo_detective.types.status

        out["status"] = capo_detective.types.status._deserialize_json(data["Status"])
    if data.get("Severity") is not None:
        import capo_detective.types.severity

        out["severity"] = capo_detective.types.severity._deserialize_json(
            data["Severity"]
        )
    if data.get("State") is not None:
        import capo_detective.types.state

        out["state"] = capo_detective.types.state._deserialize_json(data["State"])
    return out
