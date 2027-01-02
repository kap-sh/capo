"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#AmexCardSecurityCodeVersion2``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.card_expiry_date_type
    import capo_payment_cryptography_data.types.service_code_type


class AmexCardSecurityCodeVersion2(TypedDict, closed=True):
    card_expiry_date: (
        "capo_payment_cryptography_data.types.card_expiry_date_type.CardExpiryDateType"
    )
    """<p>The expiry date of a payment card.</p>"""
    service_code: (
        "capo_payment_cryptography_data.types.service_code_type.ServiceCodeType"
    )
    """<p>The service code of the AMEX payment card. This is different from the Card Security Code (CSC).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AmexCardSecurityCodeVersion2) -> dict:
    out: dict = {}
    out["CardExpiryDate"] = value["card_expiry_date"]
    out["ServiceCode"] = value["service_code"]
    return out


def _redact_sensitive(value: AmexCardSecurityCodeVersion2) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "card_expiry_date" in value:
        out["card_expiry_date"] = "*** Sensitive Data Redacted ***"
    if "service_code" in value:
        out["service_code"] = "*** Sensitive Data Redacted ***"
    return out
