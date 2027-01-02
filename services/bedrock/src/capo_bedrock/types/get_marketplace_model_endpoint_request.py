"""Generated from Smithy shape ``com.amazonaws.bedrock#GetMarketplaceModelEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.arn


class GetMarketplaceModelEndpointRequest(TypedDict, closed=True):
    endpoint_arn: "capo_bedrock.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the endpoint you want to get information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetMarketplaceModelEndpointRequest) -> dict:
    out: dict = {}
    return out
