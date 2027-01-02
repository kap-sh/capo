"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemEventSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.date_time
    import capo_ssm.types.ops_item_identity
    import capo_ssm.types.string


class OpsItemEventSummary(TypedDict, closed=True):
    ops_item_id: NotRequired["capo_ssm.types.string.String"]
    """<p>The ID of the OpsItem.</p>"""
    event_id: NotRequired["capo_ssm.types.string.String"]
    """<p>The ID of the OpsItem event.</p>"""
    source: NotRequired["capo_ssm.types.string.String"]
    """<p>The source of the OpsItem event.</p>"""
    detail_type: NotRequired["capo_ssm.types.string.String"]
    """<p>The type of information provided as a detail.</p>"""
    detail: NotRequired["capo_ssm.types.string.String"]
    """<p>Specific information about the OpsItem event.</p>"""
    created_by: NotRequired["capo_ssm.types.ops_item_identity.OpsItemIdentity"]
    """<p>Information about the user or resource that created the OpsItem event.</p>"""
    created_time: NotRequired["capo_ssm.types.date_time.DateTime"]
    """<p>The date and time the OpsItem event was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OpsItemEventSummary:
    out: OpsItemEventSummary = {}  # type: ignore[typeddict-item]
    if data.get("OpsItemId") is not None:
        out["ops_item_id"] = data["OpsItemId"]
    if data.get("EventId") is not None:
        out["event_id"] = data["EventId"]
    if data.get("Source") is not None:
        out["source"] = data["Source"]
    if data.get("DetailType") is not None:
        out["detail_type"] = data["DetailType"]
    if data.get("Detail") is not None:
        out["detail"] = data["Detail"]
    if data.get("CreatedBy") is not None:
        import capo_ssm.types.ops_item_identity

        out["created_by"] = capo_ssm.types.ops_item_identity._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("CreatedTime") is not None:
        import capo_ssm.types.date_time

        out["created_time"] = capo_ssm.types.date_time._deserialize_aws_json_1_1(
            data["CreatedTime"]
        )
    return out
