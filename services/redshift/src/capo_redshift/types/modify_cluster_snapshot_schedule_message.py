"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyClusterSnapshotScheduleMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.string


class ModifyClusterSnapshotScheduleMessage(TypedDict, closed=True):
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>A unique identifier for the cluster whose snapshot schedule you want to modify. </p>"""
    schedule_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>A unique alphanumeric identifier for the schedule that you want to associate with the cluster.</p>"""
    disassociate_schedule: NotRequired[
        "capo_redshift.types.boolean_optional.BooleanOptional"
    ]
    """<p>A boolean to indicate whether to remove the assoiciation between the cluster and the schedule.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyClusterSnapshotScheduleMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "schedule_identifier" in value:
        pairs.append(
            (f"{key_prefix}ScheduleIdentifier", str(value["schedule_identifier"]))
        )
    if "disassociate_schedule" in value:
        pairs.append(
            (
                f"{key_prefix}DisassociateSchedule",
                "true" if value["disassociate_schedule"] else "false",
            )
        )
