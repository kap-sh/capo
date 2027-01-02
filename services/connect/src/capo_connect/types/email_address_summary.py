"""Generated from Smithy shape ``com.amazonaws.connect#EmailAddressSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.boolean
    import capo_connect.types.email_address_arn
    import capo_connect.types.email_address_id


class EmailAddressSummary(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.email_address_id.EmailAddressId"]
    """<p>The unique identifier of the email address associated with the queue.</p>"""
    arn: NotRequired["capo_connect.types.email_address_arn.EmailAddressArn"]
    """<p>The Amazon Resource Name (ARN) of the email address associated with the queue.</p>"""
    is_default_outbound_email: "capo_connect.types.boolean.Boolean"
    """<p>Indicates whether this email address is configured as the default outbound email address for the queue. When set to true, this email address is used as the default sender for outbound email contacts from this queue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EmailAddressSummary:
    out: EmailAddressSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("IsDefaultOutboundEmail") is not None:
        out["is_default_outbound_email"] = data["IsDefaultOutboundEmail"]
    else:
        out["is_default_outbound_email"] = False
    return out
