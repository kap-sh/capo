"""Generated from Smithy shape ``com.amazonaws.fms#GetPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.policy
    import capo_fms.types.resource_arn


class GetPolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_fms.types.policy.Policy"]
    """<p>Information about the specified Firewall Manager policy.</p>"""
    policy_arn: NotRequired["capo_fms.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the specified policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPolicyResponse:
    out: GetPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        import capo_fms.types.policy

        out["policy"] = capo_fms.types.policy._deserialize_aws_json_1_1(data["Policy"])
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetPolicyResponse:
    out: GetPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        import capo_fms.types.policy

        out["policy"] = capo_fms.types.policy._deserialize_cbor(data["Policy"])
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    return out
