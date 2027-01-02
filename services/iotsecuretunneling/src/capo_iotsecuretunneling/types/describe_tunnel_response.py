"""Generated from Smithy shape ``com.amazonaws.iotsecuretunneling#DescribeTunnelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsecuretunneling.types.tunnel


class DescribeTunnelResponse(TypedDict, closed=True):
    tunnel: NotRequired["capo_iotsecuretunneling.types.tunnel.Tunnel"]
    """<p>The tunnel being described.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTunnelResponse:
    out: DescribeTunnelResponse = {}  # type: ignore[typeddict-item]
    if data.get("tunnel") is not None:
        import capo_iotsecuretunneling.types.tunnel

        out["tunnel"] = capo_iotsecuretunneling.types.tunnel._deserialize_aws_json_1_1(
            data["tunnel"]
        )
    return out
