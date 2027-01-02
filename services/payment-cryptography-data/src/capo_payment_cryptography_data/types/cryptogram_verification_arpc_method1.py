"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#CryptogramVerificationArpcMethod1``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.hex_length_equals4


class CryptogramVerificationArpcMethod1(TypedDict, closed=True):
    auth_response_code: (
        "capo_payment_cryptography_data.types.hex_length_equals4.HexLengthEquals4"
    )
    """<p>The auth code used to calculate APRC after ARQC verification is successful. This is the same auth code used for ARQC generation outside of Amazon Web Services Payment Cryptography.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CryptogramVerificationArpcMethod1) -> dict:
    out: dict = {}
    out["AuthResponseCode"] = value["auth_response_code"]
    return out
