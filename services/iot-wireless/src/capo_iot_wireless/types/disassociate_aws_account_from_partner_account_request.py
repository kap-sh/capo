"""Generated from Smithy shape ``com.amazonaws.iotwireless#DisassociateAwsAccountFromPartnerAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.partner_account_id
    import capo_iot_wireless.types.partner_type


class DisassociateAwsAccountFromPartnerAccountRequest(TypedDict, closed=True):
    partner_account_id: "capo_iot_wireless.types.partner_account_id.PartnerAccountId"
    """<p>The partner account ID to disassociate from the AWS account.</p>"""
    partner_type: "capo_iot_wireless.types.partner_type.PartnerType"
    """<p>The partner type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateAwsAccountFromPartnerAccountRequest) -> dict:
    out: dict = {}
    return out
