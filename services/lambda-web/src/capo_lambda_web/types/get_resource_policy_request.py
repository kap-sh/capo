"""Generated from Smithy shape ``com.amazonaws.lambdaweb#GetResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda_web.types.resource_arn


class GetResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "capo_lambda_web.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the web function.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetResourcePolicyRequest) -> dict:
    out: dict = {}
    return out
