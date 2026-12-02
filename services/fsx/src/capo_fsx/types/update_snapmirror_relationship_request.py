"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateSnapmirrorRelationshipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.snapmirror_policy_id
    import capo_fsx.types.snapmirror_relationship_id
    import capo_fsx.types.snapmirror_transfer_schedule_name
    import capo_fsx.types.throttle_in_kbps
    import capo_fsx.types.updatable_snapmirror_relationship_state


class UpdateSnapmirrorRelationshipRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    snapmirror_relationship_id: NotRequired[
        "capo_fsx.types.snapmirror_relationship_id.SnapmirrorRelationshipId"
    ]
    """<p>The ID of the SnapMirror relationship that you want to update.</p>"""
    policy_id: NotRequired["capo_fsx.types.snapmirror_policy_id.SnapmirrorPolicyId"]
    """<p>Specifies the ID of the SnapMirror policy that the SnapMirror relationship uses.</p>"""
    transfer_schedule: NotRequired[
        "capo_fsx.types.snapmirror_transfer_schedule_name.SnapmirrorTransferScheduleName"
    ]
    """<p>Specifies the name of the ONTAP schedule that determines when SnapMirror transfers data for the relationship. This schedule overrides the transfer schedule of the SnapMirror policy.</p>"""
    throttle_in_kbps: NotRequired["capo_fsx.types.throttle_in_kbps.ThrottleInKbps"]
    """<p>Specifies the maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data for the relationship. A value of <code>0</code> means that the bandwidth is unlimited. This value overrides the throttle of the SnapMirror policy.</p>"""
    state: NotRequired[
        "capo_fsx.types.updatable_snapmirror_relationship_state.UpdatableSnapmirrorRelationshipState"
    ]
    """<p>Specifies the state to set for the SnapMirror relationship:</p> <ul> <li> <p> <code>SNAPMIRRORED</code> – Resumes a paused SnapMirror relationship, or resynchronizes a broken-off SnapMirror relationship.</p> </li> <li> <p> <code>PAUSED</code> – Pauses SnapMirror transfers for the relationship.</p> </li> <li> <p> <code>BROKEN_OFF</code> – Breaks off the SnapMirror relationship, which makes the destination volume writable.</p> </li> </ul> <important> <p>Setting <code>State</code> to <code>SNAPMIRRORED</code> on a relationship that is <code>BROKEN_OFF</code> might resynchronize the relationship. A resync overwrites the destination volume with data from the source volume, and discards any data written to the destination volume that isn't present on the source volume. Use caution when you resynchronize a relationship.</p> </important>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateSnapmirrorRelationshipRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "snapmirror_relationship_id" in value:
        out["SnapmirrorRelationshipId"] = value["snapmirror_relationship_id"]
    if "policy_id" in value:
        out["PolicyId"] = value["policy_id"]
    if "transfer_schedule" in value:
        out["TransferSchedule"] = value["transfer_schedule"]
    if "throttle_in_kbps" in value:
        out["ThrottleInKbps"] = value["throttle_in_kbps"]
    if "state" in value:
        import capo_fsx.types.updatable_snapmirror_relationship_state

        out["State"] = (
            capo_fsx.types.updatable_snapmirror_relationship_state.serialize_aws_json_1_1(
                value["state"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateSnapmirrorRelationshipRequest:
    out: UpdateSnapmirrorRelationshipRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("SnapmirrorRelationshipId") is not None:
        out["snapmirror_relationship_id"] = data["SnapmirrorRelationshipId"]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    if data.get("TransferSchedule") is not None:
        out["transfer_schedule"] = data["TransferSchedule"]
    if data.get("ThrottleInKbps") is not None:
        out["throttle_in_kbps"] = data["ThrottleInKbps"]
    if data.get("State") is not None:
        import capo_fsx.types.updatable_snapmirror_relationship_state

        out["state"] = (
            capo_fsx.types.updatable_snapmirror_relationship_state.deserialize_aws_json_1_1(
                data["State"]
            )
        )
    return out
