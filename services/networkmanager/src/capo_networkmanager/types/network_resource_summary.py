"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkResourceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.resource_arn


class NetworkResourceSummary(TypedDict, closed=True):
    registered_gateway_arn: NotRequired[
        "capo_networkmanager.types.resource_arn.ResourceArn"
    ]
    """<p>The ARN of the gateway.</p>"""
    resource_arn: NotRequired["capo_networkmanager.types.resource_arn.ResourceArn"]
    """<p>The ARN of the resource.</p>"""
    resource_type: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The resource type.</p>"""
    definition: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>Information about the resource, in JSON format. Network Manager gets this information by describing the resource using its Describe API call.</p>"""
    name_tag: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The value for the Name tag.</p>"""
    is_middlebox: "capo_networkmanager.types.boolean.Boolean"
    """<p>Indicates whether this is a middlebox appliance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkResourceSummary:
    out: NetworkResourceSummary = {}  # type: ignore[typeddict-item]
    if data.get("RegisteredGatewayArn") is not None:
        out["registered_gateway_arn"] = data["RegisteredGatewayArn"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("Definition") is not None:
        out["definition"] = data["Definition"]
    if data.get("NameTag") is not None:
        out["name_tag"] = data["NameTag"]
    if data.get("IsMiddlebox") is not None:
        out["is_middlebox"] = data["IsMiddlebox"]
    else:
        out["is_middlebox"] = False
    return out
