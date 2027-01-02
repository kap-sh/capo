"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DescribeGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.gateway


class DescribeGatewayResponse(TypedDict, closed=True):
    gateway: NotRequired["capo_mediaconnect.types.gateway.Gateway"]
    """<p>The gateway that you wanted to describe. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeGatewayResponse:
    out: DescribeGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("gateway") is not None:
        import capo_mediaconnect.types.gateway

        out["gateway"] = capo_mediaconnect.types.gateway._deserialize_json(
            data["gateway"]
        )
    return out
