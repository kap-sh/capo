"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseRefreshableCloneSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_arn
    import capo_odb.types.resource_id


class AutonomousDatabaseRefreshableCloneSummary(TypedDict, closed=True):
    autonomous_database_id: NotRequired["capo_odb.types.resource_id.ResourceId"]
    """<p>The unique identifier of the refreshable clone Autonomous Database.</p>"""
    autonomous_database_arn: NotRequired["capo_odb.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the refreshable clone Autonomous Database.</p>"""
    ocid: NotRequired["str"]
    """<p>The Oracle Cloud Identifier (OCID) of the refreshable clone Autonomous Database.</p>"""
    region: NotRequired["str"]
    """<p>The Amazon Web Services Region where the refreshable clone Autonomous Database is located.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AutonomousDatabaseRefreshableCloneSummary) -> dict:
    out: dict = {}
    if "autonomous_database_id" in value:
        out["autonomousDatabaseId"] = value["autonomous_database_id"]
    if "autonomous_database_arn" in value:
        out["autonomousDatabaseArn"] = value["autonomous_database_arn"]
    if "ocid" in value:
        out["ocid"] = value["ocid"]
    if "region" in value:
        out["region"] = value["region"]
    return out


def deserialize_aws_json_1_0(data: dict) -> AutonomousDatabaseRefreshableCloneSummary:
    out: AutonomousDatabaseRefreshableCloneSummary = {}  # type: ignore[typeddict-item]
    if data.get("autonomousDatabaseId") is not None:
        out["autonomous_database_id"] = data["autonomousDatabaseId"]
    if data.get("autonomousDatabaseArn") is not None:
        out["autonomous_database_arn"] = data["autonomousDatabaseArn"]
    if data.get("ocid") is not None:
        out["ocid"] = data["ocid"]
    if data.get("region") is not None:
        out["region"] = data["region"]
    return out
