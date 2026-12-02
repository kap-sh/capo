"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateSnapshotPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_policy


class UpdateSnapshotPolicyResponse(TypedDict, closed=True):
    snapshot_policy: NotRequired["capo_fsx.types.snapshot_policy.SnapshotPolicy"]
    """<p>A description of the snapshot policy that was just updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateSnapshotPolicyResponse) -> dict:
    out: dict = {}
    if "snapshot_policy" in value:
        import capo_fsx.types.snapshot_policy

        out["SnapshotPolicy"] = capo_fsx.types.snapshot_policy.serialize_aws_json_1_1(
            value["snapshot_policy"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateSnapshotPolicyResponse:
    out: UpdateSnapshotPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotPolicy") is not None:
        import capo_fsx.types.snapshot_policy

        out["snapshot_policy"] = (
            capo_fsx.types.snapshot_policy.deserialize_aws_json_1_1(
                data["SnapshotPolicy"]
            )
        )
    return out
