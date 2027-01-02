"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RestartRouterOutputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output_arn


class RestartRouterOutputRequest(TypedDict, closed=True):
    arn: "capo_mediaconnect.types.router_output_arn.RouterOutputArn"
    """<p>The Amazon Resource Name (ARN) of the router output that you want to restart.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RestartRouterOutputRequest) -> dict:
    out: dict = {}
    return out
