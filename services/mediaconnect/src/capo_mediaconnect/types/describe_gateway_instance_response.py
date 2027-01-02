"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DescribeGatewayInstanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.gateway_instance


class DescribeGatewayInstanceResponse(TypedDict, closed=True):
    gateway_instance: NotRequired[
        "capo_mediaconnect.types.gateway_instance.GatewayInstance"
    ]
    """<p>The gateway instance that you requested a description of. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeGatewayInstanceResponse:
    out: DescribeGatewayInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("gatewayInstance") is not None:
        import capo_mediaconnect.types.gateway_instance

        out["gateway_instance"] = (
            capo_mediaconnect.types.gateway_instance._deserialize_json(
                data["gatewayInstance"]
            )
        )
    return out
