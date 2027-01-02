"""Generated from Smithy shape ``com.amazonaws.connect#ReplicationStatusSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.aws_region
    import capo_connect.types.instance_replication_status
    import capo_connect.types.replication_status_reason
    import capo_connect.types.url


class ReplicationStatusSummary(TypedDict, closed=True):
    region: NotRequired["capo_connect.types.aws_region.AwsRegion"]
    """<p>The Amazon Web Services Region. This can be either the source or the replica Region, depending where it appears in the summary list.</p>"""
    replication_status: NotRequired[
        "capo_connect.types.instance_replication_status.InstanceReplicationStatus"
    ]
    """<p>The state of the replication.</p>"""
    replication_status_reason: NotRequired[
        "capo_connect.types.replication_status_reason.ReplicationStatusReason"
    ]
    """<p>A description of the replication status. Use this information to resolve any issues that are preventing the successful replication of your Connect Customer instance to another Region.</p>"""
    regional_access_url: NotRequired["capo_connect.types.url.Url"]
    """<p>The URL that you use to access your Connect Customer instance in this Region. This value is returned only when <code>ReplicationStatus</code> is <code>INSTANCE_REPLICATION_COMPLETE</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReplicationStatusSummary:
    out: ReplicationStatusSummary = {}  # type: ignore[typeddict-item]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("ReplicationStatus") is not None:
        import capo_connect.types.instance_replication_status

        out["replication_status"] = (
            capo_connect.types.instance_replication_status._deserialize_json(
                data["ReplicationStatus"]
            )
        )
    if data.get("ReplicationStatusReason") is not None:
        out["replication_status_reason"] = data["ReplicationStatusReason"]
    if data.get("RegionalAccessUrl") is not None:
        out["regional_access_url"] = data["RegionalAccessUrl"]
    return out
