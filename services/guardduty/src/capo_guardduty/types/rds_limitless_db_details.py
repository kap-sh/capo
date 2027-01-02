"""Generated from Smithy shape ``com.amazonaws.guardduty#RdsLimitlessDbDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string
    import capo_guardduty.types.tags


class RdsLimitlessDbDetails(TypedDict, closed=True):
    db_shard_group_identifier: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name associated with the Limitless DB shard group.</p>"""
    db_shard_group_resource_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The resource identifier of the DB shard group within the Limitless Database.</p>"""
    db_shard_group_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Resource Name (ARN) that identifies the DB shard group.</p>"""
    engine: NotRequired["capo_guardduty.types.string.String"]
    """<p>The database engine of the database instance involved in the finding.</p>"""
    engine_version: NotRequired["capo_guardduty.types.string.String"]
    """<p>The version of the database engine.</p>"""
    db_cluster_identifier: NotRequired["capo_guardduty.types.string.String"]
    """<p>The name of the database cluster that is a part of the Limitless Database.</p>"""
    tags: NotRequired["capo_guardduty.types.tags.Tags"]
    """<p>Information about the tag key-value pair.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RdsLimitlessDbDetails:
    out: RdsLimitlessDbDetails = {}  # type: ignore[typeddict-item]
    if data.get("dbShardGroupIdentifier") is not None:
        out["db_shard_group_identifier"] = data["dbShardGroupIdentifier"]
    if data.get("dbShardGroupResourceId") is not None:
        out["db_shard_group_resource_id"] = data["dbShardGroupResourceId"]
    if data.get("dbShardGroupArn") is not None:
        out["db_shard_group_arn"] = data["dbShardGroupArn"]
    if data.get("engine") is not None:
        out["engine"] = data["engine"]
    if data.get("engineVersion") is not None:
        out["engine_version"] = data["engineVersion"]
    if data.get("dbClusterIdentifier") is not None:
        out["db_cluster_identifier"] = data["dbClusterIdentifier"]
    if data.get("tags") is not None:
        import capo_guardduty.types.tags

        out["tags"] = capo_guardduty.types.tags._deserialize_json(data["tags"])
    return out
