"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicyRetentionRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_label
    import capo_fsx.types.snapmirror_policy_creation_schedule_name
    import capo_fsx.types.snapmirror_policy_retention_count


class SnapmirrorPolicyRetentionRule(TypedDict, closed=True):
    label: NotRequired["capo_fsx.types.snapmirror_label.SnapmirrorLabel"]
    """<p>The SnapMirror label of the snapshots that the rule applies to.</p>"""
    count: NotRequired[
        "capo_fsx.types.snapmirror_policy_retention_count.SnapmirrorPolicyRetentionCount"
    ]
    """<p>The number of snapshots with the label to retain on the destination volume.</p>"""
    creation_schedule: NotRequired[
        "capo_fsx.types.snapmirror_policy_creation_schedule_name.SnapmirrorPolicyCreationScheduleName"
    ]
    """<p>The name of the ONTAP schedule on which SnapMirror creates snapshots with the label directly on the destination volume.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorPolicyRetentionRule) -> dict:
    out: dict = {}
    if "label" in value:
        out["Label"] = value["label"]
    if "count" in value:
        out["Count"] = value["count"]
    if "creation_schedule" in value:
        out["CreationSchedule"] = value["creation_schedule"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SnapmirrorPolicyRetentionRule:
    out: SnapmirrorPolicyRetentionRule = {}  # type: ignore[typeddict-item]
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    if data.get("CreationSchedule") is not None:
        out["creation_schedule"] = data["CreationSchedule"]
    return out
