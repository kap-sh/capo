"""Generated from Smithy shape ``com.amazonaws.guardduty#RdsDbInstanceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string
    import capo_guardduty.types.tags


class RdsDbInstanceDetails(TypedDict, closed=True):
    db_instance_identifier: NotRequired["capo_guardduty.types.string.String"]
    """<p>The identifier associated to the database instance that was involved in the finding.</p>"""
    engine: NotRequired["capo_guardduty.types.string.String"]
    """<p>The database engine of the database instance involved in the finding.</p>"""
    engine_version: NotRequired["capo_guardduty.types.string.String"]
    """<p>The version of the database engine that was involved in the finding.</p>"""
    db_cluster_identifier: NotRequired["capo_guardduty.types.string.String"]
    """<p>The identifier of the database cluster that contains the database instance ID involved in the finding.</p>"""
    db_instance_arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The Amazon Resource Name (ARN) that identifies the database instance involved in the finding.</p>"""
    dbi_resource_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The unique ID of the database resource involved in the activity that prompted GuardDuty to generate the finding.</p>"""
    tags: NotRequired["capo_guardduty.types.tags.Tags"]
    """<p>Information about the tag key-value pairs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RdsDbInstanceDetails:
    out: RdsDbInstanceDetails = {}  # type: ignore[typeddict-item]
    if data.get("dbInstanceIdentifier") is not None:
        out["db_instance_identifier"] = data["dbInstanceIdentifier"]
    if data.get("engine") is not None:
        out["engine"] = data["engine"]
    if data.get("engineVersion") is not None:
        out["engine_version"] = data["engineVersion"]
    if data.get("dbClusterIdentifier") is not None:
        out["db_cluster_identifier"] = data["dbClusterIdentifier"]
    if data.get("dbInstanceArn") is not None:
        out["db_instance_arn"] = data["dbInstanceArn"]
    if data.get("dbiResourceId") is not None:
        out["dbi_resource_id"] = data["dbiResourceId"]
    if data.get("tags") is not None:
        import capo_guardduty.types.tags

        out["tags"] = capo_guardduty.types.tags._deserialize_json(data["tags"])
    return out
