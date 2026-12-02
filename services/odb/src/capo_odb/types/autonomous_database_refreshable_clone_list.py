"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseRefreshableCloneList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.autonomous_database_refreshable_clone_summary

AutonomousDatabaseRefreshableCloneList: TypeAlias = list[
    "capo_odb.types.autonomous_database_refreshable_clone_summary.AutonomousDatabaseRefreshableCloneSummary"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AutonomousDatabaseRefreshableCloneList) -> list:
    import capo_odb.types.autonomous_database_refreshable_clone_summary

    out: list = []
    for item in value:
        out.append(
            capo_odb.types.autonomous_database_refreshable_clone_summary.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> AutonomousDatabaseRefreshableCloneList:
    import capo_odb.types.autonomous_database_refreshable_clone_summary

    out: AutonomousDatabaseRefreshableCloneList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_odb.types.autonomous_database_refreshable_clone_summary.deserialize_aws_json_1_0(
                item
            )
        )
    return out
