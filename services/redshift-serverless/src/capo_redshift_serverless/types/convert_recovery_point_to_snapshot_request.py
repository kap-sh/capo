"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ConvertRecoveryPointToSnapshotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.tag_list


class ConvertRecoveryPointToSnapshotRequest(TypedDict, closed=True):
    recovery_point_id: "str"
    """<p>The unique identifier of the recovery point.</p>"""
    snapshot_name: "str"
    """<p>The name of the snapshot.</p>"""
    retention_period: NotRequired["int"]
    """<p>How long to retain the snapshot.</p>"""
    tags: NotRequired["capo_redshift_serverless.types.tag_list.TagList"]
    """<p>An array of <a href="https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_Tag.html">Tag objects</a> to associate with the created snapshot.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConvertRecoveryPointToSnapshotRequest) -> dict:
    out: dict = {}
    out["recoveryPointId"] = value["recovery_point_id"]
    out["snapshotName"] = value["snapshot_name"]
    if "retention_period" in value:
        out["retentionPeriod"] = value["retention_period"]
    if "tags" in value:
        import capo_redshift_serverless.types.tag_list

        out["tags"] = capo_redshift_serverless.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
