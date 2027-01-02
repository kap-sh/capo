"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyClusterMaintenanceMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.integer_optional
    import capo_redshift.types.string
    import capo_redshift.types.t_stamp


class ModifyClusterMaintenanceMessage(TypedDict, closed=True):
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>A unique identifier for the cluster.</p>"""
    defer_maintenance: NotRequired[
        "capo_redshift.types.boolean_optional.BooleanOptional"
    ]
    """<p>A boolean indicating whether to enable the deferred maintenance window. </p>"""
    defer_maintenance_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>A unique identifier for the deferred maintenance window.</p>"""
    defer_maintenance_start_time: NotRequired["capo_redshift.types.t_stamp.TStamp"]
    """<p>A timestamp indicating the start time for the deferred maintenance window.</p>"""
    defer_maintenance_end_time: NotRequired["capo_redshift.types.t_stamp.TStamp"]
    """<p>A timestamp indicating end time for the deferred maintenance window. If you specify an end time, you can't specify a duration.</p>"""
    defer_maintenance_duration: NotRequired[
        "capo_redshift.types.integer_optional.IntegerOptional"
    ]
    """<p>An integer indicating the duration of the maintenance window in days. If you specify a duration, you can't specify an end time. The duration must be 60 days or less.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyClusterMaintenanceMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "defer_maintenance" in value:
        pairs.append(
            (
                f"{key_prefix}DeferMaintenance",
                "true" if value["defer_maintenance"] else "false",
            )
        )
    if "defer_maintenance_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}DeferMaintenanceIdentifier",
                str(value["defer_maintenance_identifier"]),
            )
        )
    if "defer_maintenance_start_time" in value:
        import capo_redshift.types.t_stamp

        capo_redshift.types.t_stamp._serialize_query(
            value["defer_maintenance_start_time"],
            pairs,
            f"{key_prefix}DeferMaintenanceStartTime",
        )
    if "defer_maintenance_end_time" in value:
        import capo_redshift.types.t_stamp

        capo_redshift.types.t_stamp._serialize_query(
            value["defer_maintenance_end_time"],
            pairs,
            f"{key_prefix}DeferMaintenanceEndTime",
        )
    if "defer_maintenance_duration" in value:
        pairs.append(
            (
                f"{key_prefix}DeferMaintenanceDuration",
                str(value["defer_maintenance_duration"]),
            )
        )
