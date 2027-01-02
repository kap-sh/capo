"""Generated from Smithy shape ``com.amazonaws.kendra#GroupOrderingIdSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.failure_reason
    import capo_kendra.types.principal_mapping_status
    import capo_kendra.types.principal_ordering_id
    import capo_kendra.types.timestamp


class GroupOrderingIdSummary(TypedDict, closed=True):
    status: NotRequired[
        "capo_kendra.types.principal_mapping_status.PrincipalMappingStatus"
    ]
    """<p>The current processing status of actions for mapping users to their groups. The status can be either <code>PROCESSING</code>, <code>SUCCEEDED</code>, <code>DELETING</code>, <code>DELETED</code>, or <code>FAILED</code>.</p>"""
    last_updated_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when an action was last updated. An action can be a <code>PUT</code> or <code>DELETE</code> action for mapping users to their groups.</p>"""
    received_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when an action was received by Amazon Kendra. An action can be a <code>PUT</code> or <code>DELETE</code> action for mapping users to their groups.</p>"""
    ordering_id: NotRequired[
        "capo_kendra.types.principal_ordering_id.PrincipalOrderingId"
    ]
    """<p>The order in which actions should complete processing. An action can be a <code>PUT</code> or <code>DELETE</code> action for mapping users to their groups.</p>"""
    failure_reason: NotRequired["capo_kendra.types.failure_reason.FailureReason"]
    """<p>The reason an action could not be processed. An action can be a <code>PUT</code> or <code>DELETE</code> action for mapping users to their groups.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GroupOrderingIdSummary:
    out: GroupOrderingIdSummary = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_kendra.types.principal_mapping_status

        out["status"] = (
            capo_kendra.types.principal_mapping_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_kendra.types.timestamp

        out["last_updated_at"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["LastUpdatedAt"]
        )
    if data.get("ReceivedAt") is not None:
        import capo_kendra.types.timestamp

        out["received_at"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["ReceivedAt"]
        )
    if data.get("OrderingId") is not None:
        out["ordering_id"] = data["OrderingId"]
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
