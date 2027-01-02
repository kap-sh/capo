"""Generated from Smithy shape ``com.amazonaws.connect#EmailRecipient``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.endpoint_address
    import capo_connect.types.endpoint_display_name


class EmailRecipient(TypedDict, closed=True):
    address: NotRequired["capo_connect.types.endpoint_address.EndpointAddress"]
    """<p>Address of the email recipient.</p>"""
    display_name: NotRequired[
        "capo_connect.types.endpoint_display_name.EndpointDisplayName"
    ]
    """<p>Display name of the email recipient.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EmailRecipient:
    out: EmailRecipient = {}  # type: ignore[typeddict-item]
    if data.get("Address") is not None:
        out["address"] = data["Address"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    return out
