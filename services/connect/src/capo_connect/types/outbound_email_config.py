"""Generated from Smithy shape ``com.amazonaws.connect#OutboundEmailConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.email_address_id


class OutboundEmailConfig(TypedDict, closed=True):
    outbound_email_address_id: NotRequired[
        "capo_connect.types.email_address_id.EmailAddressId"
    ]
    """<p>The identifier of the email address.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OutboundEmailConfig) -> dict:
    out: dict = {}
    if "outbound_email_address_id" in value:
        out["OutboundEmailAddressId"] = value["outbound_email_address_id"]
    return out


def _deserialize_json(data: dict) -> OutboundEmailConfig:
    out: OutboundEmailConfig = {}  # type: ignore[typeddict-item]
    if data.get("OutboundEmailAddressId") is not None:
        out["outbound_email_address_id"] = data["OutboundEmailAddressId"]
    return out
