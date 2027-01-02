"""Generated from Smithy shape ``com.amazonaws.sesv2#PutAccountDeliveryAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.account_shared_pool_delivery_mode


class PutAccountDeliveryAttributesRequest(TypedDict, closed=True):
    shared_pool_delivery_mode: "capo_sesv2.types.account_shared_pool_delivery_mode.AccountSharedPoolDeliveryMode"
    """<p>The shared pool delivery mode for your Amazon SES account in the current Amazon Web Services Region. This mode applies to email that you send from shared IP addresses. Can be one of the following:</p> <ul> <li> <p> <code>GLOBAL</code> – Amazon SES delivers from your sending Region first and, when it improves your deliverability, also uses Amazon SES shared IP addresses with established sending history in other Amazon Web Services Regions within the same Amazon Web Services partition.</p> </li> <li> <p> <code>REGIONAL</code> – Amazon SES delivers your email only from shared IP addresses in your sending Region.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutAccountDeliveryAttributesRequest) -> dict:
    out: dict = {}
    import capo_sesv2.types.account_shared_pool_delivery_mode

    out["SharedPoolDeliveryMode"] = (
        capo_sesv2.types.account_shared_pool_delivery_mode._serialize_json(
            value["shared_pool_delivery_mode"]
        )
    )
    return out
