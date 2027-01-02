"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RestartRouterInputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_input_arn


class RestartRouterInputRequest(TypedDict, closed=True):
    arn: "capo_mediaconnect.types.router_input_arn.RouterInputArn"
    """<p>The Amazon Resource Name (ARN) of the router input that you want to restart.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RestartRouterInputRequest) -> dict:
    out: dict = {}
    return out
