"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateSnapshotPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.flag
    import capo_fsx.types.snapshot_policy_id


class UpdateSnapshotPolicyRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    snapshot_policy_id: NotRequired[
        "capo_fsx.types.snapshot_policy_id.SnapshotPolicyId"
    ]
    """<p>The ID of the snapshot policy that you want to update.</p>"""
    enabled: NotRequired["capo_fsx.types.flag.Flag"]
    """<p>Specifies whether the snapshot policy is enabled.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateSnapshotPolicyRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "snapshot_policy_id" in value:
        out["SnapshotPolicyId"] = value["snapshot_policy_id"]
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateSnapshotPolicyRequest:
    out: UpdateSnapshotPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("SnapshotPolicyId") is not None:
        out["snapshot_policy_id"] = data["SnapshotPolicyId"]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    return out
