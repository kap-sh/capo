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
def serialize_json(value: DisassociateAwsAccountFromPartnerAccountRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociateAwsAccountFromPartnerAccountRequest:
    out: DisassociateAwsAccountFromPartnerAccountRequest = {}  # type: ignore[typeddict-item]
    if data.get("PartnerAccountId") is not None:
        out["partner_account_id"] = data["PartnerAccountId"]
    else:
        out["partner_account_id"] = ""
    if data.get("PartnerType") is not None:
        import capo_iot_wireless.types.partner_type

        out["partner_type"] = capo_iot_wireless.types.partner_type.deserialize_json(
            data["PartnerType"]
        )
    else:
        import typing

        out["partner_type"] = typing.cast(
            "capo_iot_wireless.types.partner_type.PartnerType", ""
        )
    return out
