"""Generated from Smithy shape ``com.amazonaws.pinpointemail#GetDedicatedIpResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.dedicated_ip


class GetDedicatedIpResponse(TypedDict, closed=True):
    dedicated_ip: NotRequired["capo_pinpoint_email.types.dedicated_ip.DedicatedIp"]
    """<p>An object that contains information about a dedicated IP address.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDedicatedIpResponse:
    out: GetDedicatedIpResponse = {}  # type: ignore[typeddict-item]
    if data.get("DedicatedIp") is not None:
        import capo_pinpoint_email.types.dedicated_ip

        out["dedicated_ip"] = capo_pinpoint_email.types.dedicated_ip._deserialize_json(
            data["DedicatedIp"]
        )
    return out
