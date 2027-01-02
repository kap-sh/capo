"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationSnapshotConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.boolean_object
    import capo_kinesis_analytics_v2.types.snapshot_mode


class ApplicationSnapshotConfigurationDescription(TypedDict, closed=True):
    snapshots_enabled: "capo_kinesis_analytics_v2.types.boolean_object.BooleanObject"
    """<p>Describes whether snapshots are enabled for a Managed Service for Apache Flink application.</p>"""
    snapshot_mode: NotRequired[
        "capo_kinesis_analytics_v2.types.snapshot_mode.SnapshotMode"
    ]
    """<p>Describes the snapshot mode of a Managed Service for Apache Flink application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ApplicationSnapshotConfigurationDescription:
    out: ApplicationSnapshotConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotsEnabled") is not None:
        out["snapshots_enabled"] = data["SnapshotsEnabled"]
    else:
        out["snapshots_enabled"] = False
    if data.get("SnapshotMode") is not None:
        import capo_kinesis_analytics_v2.types.snapshot_mode

        out["snapshot_mode"] = (
            capo_kinesis_analytics_v2.types.snapshot_mode._deserialize_aws_json_1_1(
                data["SnapshotMode"]
            )
        )
    return out
