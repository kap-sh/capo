"""Generated from Smithy shape ``com.amazonaws.batch#UpdateQuotaShareRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.quota_share_capacity_limits
    import capo_batch.types.quota_share_preemption_configuration
    import capo_batch.types.quota_share_resource_sharing_configuration
    import capo_batch.types.quota_share_state
    import capo_batch.types.string


class UpdateQuotaShareRequest(TypedDict, closed=True):
    quota_share_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the quota share to update.</p>"""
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
    """<p>The state of the quota share. If the quota share is <code>ENABLED</code>, it is able to accept jobs. If the quota share is <code>DISABLED</code>, new jobs won't be accepted but jobs already submitted can finish.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateQuotaShareRequest) -> dict:
    out: dict = {}
    if "quota_share_arn" in value:
        out["quotaShareArn"] = value["quota_share_arn"]
    if "capacity_limits" in value:
        import capo_batch.types.quota_share_capacity_limits

        out["capacityLimits"] = (
            capo_batch.types.quota_share_capacity_limits._serialize_json(
                value["capacity_limits"]
            )
        )
    if "resource_sharing_configuration" in value:
        import capo_batch.types.quota_share_resource_sharing_configuration

        out["resourceSharingConfiguration"] = (
            capo_batch.types.quota_share_resource_sharing_configuration._serialize_json(
                value["resource_sharing_configuration"]
            )
        )
    if "preemption_configuration" in value:
        import capo_batch.types.quota_share_preemption_configuration

        out["preemptionConfiguration"] = (
            capo_batch.types.quota_share_preemption_configuration._serialize_json(
                value["preemption_configuration"]
            )
        )
    if "state" in value:
        import capo_batch.types.quota_share_state

        out["state"] = capo_batch.types.quota_share_state._serialize_json(
            value["state"]
        )
    return out
