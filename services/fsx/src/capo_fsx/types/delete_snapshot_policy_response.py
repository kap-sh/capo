"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteSnapshotPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_policy_id
    import capo_fsx.types.snapshot_policy_lifecycle


class DeleteSnapshotPolicyResponse(TypedDict, closed=True):
    snapshot_policy_id: NotRequired[
        "capo_fsx.types.snapshot_policy_id.SnapshotPolicyId"
    ]
    """<p>The ID of the snapshot policy that's being deleted.</p>"""
    lifecycle: NotRequired[
        "capo_fsx.types.snapshot_policy_lifecycle.SnapshotPolicyLifecycle"
    ]
    """<p>The lifecycle state of the snapshot policy being deleted. If the <code>DeleteSnapshotPolicy</code> operation is successful, this value is <code>DELETING</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteSnapshotPolicyResponse:
    out: DeleteSnapshotPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotPolicyId") is not None:
        out["snapshot_policy_id"] = data["SnapshotPolicyId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.snapshot_policy_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.snapshot_policy_lifecycle._deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    return out
