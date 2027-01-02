"""Generated from Smithy shape ``com.amazonaws.inspector2#CisTargetResourceAggregation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.account_id
    import capo_inspector2.types.cis_scan_arn
    import capo_inspector2.types.cis_target_status
    import capo_inspector2.types.cis_target_status_reason
    import capo_inspector2.types.resource_id
    import capo_inspector2.types.status_counts
    import capo_inspector2.types.target_resource_tags


class CisTargetResourceAggregation(TypedDict, closed=True):
    scan_arn: "capo_inspector2.types.cis_scan_arn.CisScanArn"
    """<p>The scan ARN for the CIS target resource.</p>"""
    target_resource_id: NotRequired["capo_inspector2.types.resource_id.ResourceId"]
    """<p>The ID of the target resource.</p>"""
    account_id: NotRequired["capo_inspector2.types.account_id.AccountId"]
    """<p>The account ID for the CIS target resource.</p>"""
    target_resource_tags: NotRequired[
        "capo_inspector2.types.target_resource_tags.TargetResourceTags"
    ]
    """<p>The tag for the target resource.</p>"""
    status_counts: NotRequired["capo_inspector2.types.status_counts.StatusCounts"]
    """<p>The target resource status counts.</p>"""
    platform: NotRequired["str"]
    """<p>The platform for the CIS target resource.</p>"""
    target_status: NotRequired[
        "capo_inspector2.types.cis_target_status.CisTargetStatus"
    ]
    """<p>The status of the target resource.</p>"""
    target_status_reason: NotRequired[
        "capo_inspector2.types.cis_target_status_reason.CisTargetStatusReason"
    ]
    """<p>The reason for the target resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CisTargetResourceAggregation:
    out: CisTargetResourceAggregation = {}  # type: ignore[typeddict-item]
    if data.get("scanArn") is not None:
        out["scan_arn"] = data["scanArn"]
    else:
        out["scan_arn"] = ""
    if data.get("targetResourceId") is not None:
        out["target_resource_id"] = data["targetResourceId"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("targetResourceTags") is not None:
        import capo_inspector2.types.target_resource_tags

        out["target_resource_tags"] = (
            capo_inspector2.types.target_resource_tags._deserialize_json(
                data["targetResourceTags"]
            )
        )
    if data.get("statusCounts") is not None:
        import capo_inspector2.types.status_counts

        out["status_counts"] = capo_inspector2.types.status_counts._deserialize_json(
            data["statusCounts"]
        )
    if data.get("platform") is not None:
        out["platform"] = data["platform"]
    if data.get("targetStatus") is not None:
        import capo_inspector2.types.cis_target_status

        out["target_status"] = (
            capo_inspector2.types.cis_target_status._deserialize_json(
                data["targetStatus"]
            )
        )
    if data.get("targetStatusReason") is not None:
        import capo_inspector2.types.cis_target_status_reason

        out["target_status_reason"] = (
            capo_inspector2.types.cis_target_status_reason._deserialize_json(
                data["targetStatusReason"]
            )
        )
    return out
