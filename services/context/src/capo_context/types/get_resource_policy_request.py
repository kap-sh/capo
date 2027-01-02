"""Generated from Smithy shape ``com.amazonaws.context#GetResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.resource_policy_resource_arn


class GetResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_context.types.resource_policy_resource_arn.ResourcePolicyResourceArn"
    )
    """<p>ARN of the agent context.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetResourcePolicyRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    return out
