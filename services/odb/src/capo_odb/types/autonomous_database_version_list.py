"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.autonomous_database_version_summary

AutonomousDatabaseVersionList: TypeAlias = list[
    "capo_odb.types.autonomous_database_version_summary.AutonomousDatabaseVersionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AutonomousDatabaseVersionList:
    import capo_odb.types.autonomous_database_version_summary

    out: AutonomousDatabaseVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_odb.types.autonomous_database_version_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
