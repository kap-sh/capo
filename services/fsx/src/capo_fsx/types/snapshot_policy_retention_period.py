"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicyRetentionPeriod``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_policy_retention_period_type
    import capo_fsx.types.snapshot_policy_retention_period_value


class SnapshotPolicyRetentionPeriod(TypedDict, closed=True):
    type: NotRequired[
        "capo_fsx.types.snapshot_policy_retention_period_type.SnapshotPolicyRetentionPeriodType"
    ]
    """<p>The unit of time for the retention period. If you set it to <code>INFINITE</code>, the snapshots are retained forever.</p>"""
    value: NotRequired[
        "capo_fsx.types.snapshot_policy_retention_period_value.SnapshotPolicyRetentionPeriodValue"
    ]
    """<p>Defines the amount of time for the retention period. You can't set a value for <code>INFINITE</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotPolicyRetentionPeriod) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_fsx.types.snapshot_policy_retention_period_type

        out["Type"] = (
            capo_fsx.types.snapshot_policy_retention_period_type._serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SnapshotPolicyRetentionPeriod:
    out: SnapshotPolicyRetentionPeriod = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_fsx.types.snapshot_policy_retention_period_type

        out["type"] = (
            capo_fsx.types.snapshot_policy_retention_period_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
