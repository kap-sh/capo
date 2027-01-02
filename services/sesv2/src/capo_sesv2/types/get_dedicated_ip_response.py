"""Generated from Smithy shape ``com.amazonaws.sesv2#GetDedicatedIpResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.dedicated_ip


class GetDedicatedIpResponse(TypedDict, closed=True):
    dedicated_ip: NotRequired["capo_sesv2.types.dedicated_ip.DedicatedIp"]
    """<p>An object that contains information about a dedicated IP address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDedicatedIpResponse:
    out: GetDedicatedIpResponse = {}  # type: ignore[typeddict-item]
    if data.get("DedicatedIp") is not None:
        import capo_sesv2.types.dedicated_ip

        out["dedicated_ip"] = capo_sesv2.types.dedicated_ip._deserialize_json(
            data["DedicatedIp"]
        )
    return out
