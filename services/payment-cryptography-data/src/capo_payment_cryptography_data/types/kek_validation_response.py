"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#KekValidationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.as2805_random_key_material


class KekValidationResponse(TypedDict, closed=True):
    random_key_send: "capo_payment_cryptography_data.types.as2805_random_key_material.As2805RandomKeyMaterial"
    """<p>The random key send value received from the initiating node to generate a KEK validation response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KekValidationResponse) -> dict:
    out: dict = {}
    out["RandomKeySend"] = value["random_key_send"]
    return out


def _redact_sensitive(value: KekValidationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "random_key_send" in value:
        out["random_key_send"] = "*** Sensitive Data Redacted ***"
    return out
