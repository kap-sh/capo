"""Generated from Smithy shape ``com.amazonaws.pinpointemail#GetDedicatedIpRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.ip


class GetDedicatedIpRequest(TypedDict, closed=True):
    ip: "capo_pinpoint_email.types.ip.Ip"
    """<p>The IP address that you want to obtain more information about. The value you specify has to be a dedicated IP address that's assocaited with your Amazon Pinpoint account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDedicatedIpRequest) -> dict:
    out: dict = {}
    return out
