"""Generated from Smithy shape ``com.amazonaws.shield#EnableApplicationLayerAutomaticResponseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_shield.types.resource_arn
    import capo_shield.types.response_action


class EnableApplicationLayerAutomaticResponseRequest(TypedDict, closed=True):
    resource_arn: "capo_shield.types.resource_arn.ResourceArn"
    """<p>The ARN (Amazon Resource Name) of the protected resource.</p>"""
    action: "capo_shield.types.response_action.ResponseAction"
    """<p>Specifies the action setting that Shield Advanced should use in the WAF rules that it creates on behalf of the protected resource in response to DDoS attacks. You specify this as part of the configuration for the automatic application layer DDoS mitigation feature, when you enable or update automatic mitigation. Shield Advanced creates the WAF rules in a Shield Advanced-managed rule group, inside the web ACL that you have associated with the resource. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: EnableApplicationLayerAutomaticResponseRequest,
) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_shield.types.response_action

    out["Action"] = capo_shield.types.response_action._serialize_aws_json_1_1(
        value["action"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EnableApplicationLayerAutomaticResponseRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_shield.types.response_action

    out["Action"] = capo_shield.types.response_action._serialize_cbor(value["action"])
    return out
