"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateSnapmirrorPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.flag
    import capo_fsx.types.snapmirror_policy_id
    import capo_fsx.types.snapmirror_policy_retention_rules
    import capo_fsx.types.snapmirror_transfer_schedule_name
    import capo_fsx.types.throttle_in_kbps


class UpdateSnapmirrorPolicyRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    snapmirror_policy_id: NotRequired[
        "capo_fsx.types.snapmirror_policy_id.SnapmirrorPolicyId"
    ]
    """<p>The ID of the SnapMirror policy that you want to update.</p>"""
    retention_rules: NotRequired[
        "capo_fsx.types.snapmirror_policy_retention_rules.SnapmirrorPolicyRetentionRules"
    ]
    """<p>Specifies the rules that determine which snapshots SnapMirror retains on the destination volume, based on their SnapMirror labels. The rules that you specify replace all the SnapMirror policy's existing retention rules. To keep an existing rule, include it in the list. To remove all retention rules, specify an empty list.</p>"""
    transfer_schedule: NotRequired[
        "capo_fsx.types.snapmirror_transfer_schedule_name.SnapmirrorTransferScheduleName"
    ]
    """<p>Specifies the name of the ONTAP schedule that determines when SnapMirror transfers data. To remove the transfer schedule, specify an empty string.</p>"""
    network_compression_enabled: NotRequired["capo_fsx.types.flag.Flag"]
    """<p>Specifies whether SnapMirror compresses data when it transfers the data over the network.</p>"""
    throttle_in_kbps: NotRequired["capo_fsx.types.throttle_in_kbps.ThrottleInKbps"]
    """<p>Specifies the maximum bandwidth, in kilobytes per second (KBps), that SnapMirror uses to transfer data. A value of <code>0</code> means that the bandwidth is unlimited.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateSnapmirrorPolicyRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "snapmirror_policy_id" in value:
        out["SnapmirrorPolicyId"] = value["snapmirror_policy_id"]
    if "retention_rules" in value:
        import capo_fsx.types.snapmirror_policy_retention_rules

        out["RetentionRules"] = (
            capo_fsx.types.snapmirror_policy_retention_rules.serialize_aws_json_1_1(
                value["retention_rules"]
            )
        )
    if "transfer_schedule" in value:
        out["TransferSchedule"] = value["transfer_schedule"]
    if "network_compression_enabled" in value:
        out["NetworkCompressionEnabled"] = value["network_compression_enabled"]
    if "throttle_in_kbps" in value:
        out["ThrottleInKbps"] = value["throttle_in_kbps"]
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateSnapmirrorPolicyRequest:
    out: UpdateSnapmirrorPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("SnapmirrorPolicyId") is not None:
        out["snapmirror_policy_id"] = data["SnapmirrorPolicyId"]
    if data.get("RetentionRules") is not None:
        import capo_fsx.types.snapmirror_policy_retention_rules

        out["retention_rules"] = (
            capo_fsx.types.snapmirror_policy_retention_rules.deserialize_aws_json_1_1(
                data["RetentionRules"]
            )
        )
    if data.get("TransferSchedule") is not None:
        out["transfer_schedule"] = data["TransferSchedule"]
    if data.get("NetworkCompressionEnabled") is not None:
        out["network_compression_enabled"] = data["NetworkCompressionEnabled"]
    if data.get("ThrottleInKbps") is not None:
        out["throttle_in_kbps"] = data["ThrottleInKbps"]
    return out
