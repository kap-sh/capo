"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.resource_arn


class DeleteResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "capo_networkmanager.types.resource_arn.ResourceArn"
    """<p>The ARN of the policy to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteResourcePolicyRequest) -> dict:
    out: dict = {}
    return out
