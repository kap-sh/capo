"""Generated from Smithy shape ``com.amazonaws.odb#CrossRegionDisasterRecoveryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.arn
    import capo_odb.types.disaster_recovery_type


class CrossRegionDisasterRecoveryConfiguration(TypedDict, closed=True):
    source_autonomous_database_arn: "capo_odb.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the source Autonomous Database for the cross-Region disaster recovery configuration.</p>"""
    remote_disaster_recovery_type: (
        "capo_odb.types.disaster_recovery_type.DisasterRecoveryType"
    )
    """<p>The type of remote disaster recovery to configure, either Autonomous Data Guard or backup-based.</p>"""
    is_replicate_automatic_backups: NotRequired["bool"]
    """<p>Indicates whether automatic backups are replicated to the disaster recovery database.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CrossRegionDisasterRecoveryConfiguration) -> dict:
    out: dict = {}
    out["sourceAutonomousDatabaseArn"] = value["source_autonomous_database_arn"]
    import capo_odb.types.disaster_recovery_type

    out["remoteDisasterRecoveryType"] = (
        capo_odb.types.disaster_recovery_type._serialize_aws_json_1_0(
            value["remote_disaster_recovery_type"]
        )
    )
    if "is_replicate_automatic_backups" in value:
        out["isReplicateAutomaticBackups"] = value["is_replicate_automatic_backups"]
    return out
