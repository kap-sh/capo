"""Generated from Smithy shape ``com.amazonaws.batch#DescribeQuotaShareResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.quota_share_capacity_limits
    import capo_batch.types.quota_share_preemption_configuration
    import capo_batch.types.quota_share_resource_sharing_configuration
    import capo_batch.types.quota_share_state
    import capo_batch.types.quota_share_status
    import capo_batch.types.string
    import capo_batch.types.tagris_tags_map


class DescribeQuotaShareResponse(TypedDict, closed=True):
    quota_share_name: NotRequired["capo_batch.types.string.String"]
    """<p>The name of the quota share.</p>"""
    quota_share_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the quota share.</p>"""
    job_queue_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The ARN of the job queue associated with the quota share.</p>"""
    capacity_limits: NotRequired[
        "capo_batch.types.quota_share_capacity_limits.QuotaShareCapacityLimits"
    ]
    """<p>A list that specifies the quantity and type of compute capacity allocated to the quota share.</p>"""
    resource_sharing_configuration: NotRequired[
        "capo_batch.types.quota_share_resource_sharing_configuration.QuotaShareResourceSharingConfiguration"
    ]
    """<p>Specifies whether a quota share reserves, lends, or both lends and borrows idle compute capacity.</p>"""
    preemption_configuration: NotRequired[
        "capo_batch.types.quota_share_preemption_configuration.QuotaSharePreemptionConfiguration"
    ]
    """<p>Specifies the preemption behavior for jobs in a quota share.</p>"""
    state: NotRequired["capo_batch.types.quota_share_state.QuotaShareState"]
    """<p>The state of the quota share.</p>"""
    status: NotRequired["capo_batch.types.quota_share_status.QuotaShareStatus"]
    """<p>The current status of the quota share.</p>"""
    tags: NotRequired["capo_batch.types.tagris_tags_map.TagrisTagsMap"]
    """<p>The tags applied to the quota share.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeQuotaShareResponse:
    out: DescribeQuotaShareResponse = {}  # type: ignore[typeddict-item]
    if data.get("quotaShareName") is not None:
        out["quota_share_name"] = data["quotaShareName"]
    if data.get("quotaShareArn") is not None:
        out["quota_share_arn"] = data["quotaShareArn"]
    if data.get("jobQueueArn") is not None:
        out["job_queue_arn"] = data["jobQueueArn"]
    if data.get("capacityLimits") is not None:
        import capo_batch.types.quota_share_capacity_limits

        out["capacity_limits"] = (
            capo_batch.types.quota_share_capacity_limits._deserialize_json(
                data["capacityLimits"]
            )
        )
    if data.get("resourceSharingConfiguration") is not None:
        import capo_batch.types.quota_share_resource_sharing_configuration

        out["resource_sharing_configuration"] = (
            capo_batch.types.quota_share_resource_sharing_configuration._deserialize_json(
                data["resourceSharingConfiguration"]
            )
        )
    if data.get("preemptionConfiguration") is not None:
        import capo_batch.types.quota_share_preemption_configuration

        out["preemption_configuration"] = (
            capo_batch.types.quota_share_preemption_configuration._deserialize_json(
                data["preemptionConfiguration"]
            )
        )
    if data.get("state") is not None:
        import capo_batch.types.quota_share_state

        out["state"] = capo_batch.types.quota_share_state._deserialize_json(
            data["state"]
        )
    if data.get("status") is not None:
        import capo_batch.types.quota_share_status

        out["status"] = capo_batch.types.quota_share_status._deserialize_json(
            data["status"]
        )
    if data.get("tags") is not None:
        import capo_batch.types.tagris_tags_map

        out["tags"] = capo_batch.types.tagris_tags_map._deserialize_json(data["tags"])
    return out
