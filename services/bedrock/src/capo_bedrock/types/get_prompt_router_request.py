"""Generated from Smithy shape ``com.amazonaws.bedrock#GetPromptRouterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.prompt_router_arn


class GetPromptRouterRequest(TypedDict, closed=True):
    prompt_router_arn: "capo_bedrock.types.prompt_router_arn.PromptRouterArn"
    """<p>The prompt router's ARN</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetPromptRouterRequest) -> dict:
    out: dict = {}
    return out
