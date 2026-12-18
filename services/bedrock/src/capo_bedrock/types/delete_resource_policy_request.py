"""Generated from Smithy shape ``com.amazonaws.bedrock#DeleteResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.resource_policy_resource_arn


class DeleteResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_bedrock.types.resource_policy_resource_arn.ResourcePolicyResourceArn"
    )
    """<p>The ARN of the Bedrock resource to which this resource policy applies.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteResourcePolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteResourcePolicyRequest:
    out: DeleteResourcePolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    return out
