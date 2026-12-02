"""Generated from Smithy shape ``com.amazonaws.fsx#CreateSnapmirrorRelationshipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.create_snapmirror_destination
    import capo_fsx.types.create_snapmirror_source
    import capo_fsx.types.snapmirror_policy_id
    import capo_fsx.types.snapmirror_transfer_schedule_name
    import capo_fsx.types.tags
    import capo_fsx.types.throttle_in_kbps


class CreateSnapmirrorRelationshipRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    source: NotRequired[
        "capo_fsx.types.create_snapmirror_source.CreateSnapmirrorSource"
    ]
    """<p>Specifies the source endpoint of the SnapMirror relationship.</p>"""
    destination: NotRequired[
        "capo_fsx.types.create_snapmirror_destination.CreateSnapmirrorDestination"
    ]
    """<p>Specifies the destination endpoint of the SnapMirror relationship.</p>"""
    policy_id: NotRequired["capo_fsx.types.snapmirror_policy_id.SnapmirrorPolicyId"]
    """<p>Specifies the ID of the SnapMirror policy that the SnapMirror relationship uses.</p>"""
    transfer_schedule: NotRequired[
        "capo_fsx.types.snapmirror_transfer_schedule_name.SnapmirrorTransferScheduleName"
    ]
    """<p>Specifies the name of the ONTAP schedule that determines when SnapMirror transfers data for the relationship. This schedule overrides the transfer schedule of the SnapMirror policy.</p>"""
    throttle_in_kbps: NotRequired["capo_fsx.types.throttle_in_kbps.ThrottleInKbps"]
    """<p>Specifies the maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data for the relationship. A value of <code>0</code> means that the bandwidth is unlimited. This value overrides the throttle of the SnapMirror policy.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateSnapmirrorRelationshipRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "source" in value:
        import capo_fsx.types.create_snapmirror_source

        out["Source"] = capo_fsx.types.create_snapmirror_source.serialize_aws_json_1_1(
            value["source"]
        )
    if "destination" in value:
        import capo_fsx.types.create_snapmirror_destination

        out["Destination"] = (
            capo_fsx.types.create_snapmirror_destination.serialize_aws_json_1_1(
                value["destination"]
            )
        )
    if "policy_id" in value:
        out["PolicyId"] = value["policy_id"]
    if "transfer_schedule" in value:
        out["TransferSchedule"] = value["transfer_schedule"]
    if "throttle_in_kbps" in value:
        out["ThrottleInKbps"] = value["throttle_in_kbps"]
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateSnapmirrorRelationshipRequest:
    out: CreateSnapmirrorRelationshipRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("Source") is not None:
        import capo_fsx.types.create_snapmirror_source

        out["source"] = (
            capo_fsx.types.create_snapmirror_source.deserialize_aws_json_1_1(
                data["Source"]
            )
        )
    if data.get("Destination") is not None:
        import capo_fsx.types.create_snapmirror_destination

        out["destination"] = (
            capo_fsx.types.create_snapmirror_destination.deserialize_aws_json_1_1(
                data["Destination"]
            )
        )
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    if data.get("TransferSchedule") is not None:
        out["transfer_schedule"] = data["TransferSchedule"]
    if data.get("ThrottleInKbps") is not None:
        out["throttle_in_kbps"] = data["ThrottleInKbps"]
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    return out
