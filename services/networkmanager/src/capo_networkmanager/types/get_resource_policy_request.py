"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.resource_arn


class GetResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "capo_networkmanager.types.resource_arn.ResourceArn"
    """<p>The ARN of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourcePolicyRequest) -> dict:
    out: dict = {}
    return out
