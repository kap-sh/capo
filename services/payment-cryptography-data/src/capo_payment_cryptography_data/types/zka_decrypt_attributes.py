"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#ZkaDecryptAttributes``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.initialization_vector_type
    import capo_payment_cryptography_data.types.zka_encryption_mode
    import capo_payment_cryptography_data.types.zka_random_value


class ZkaDecryptAttributes(TypedDict, closed=True):
    mode: "capo_payment_cryptography_data.types.zka_encryption_mode.ZkaEncryptionMode"
    """<p>The block cipher method to use for decryption.</p>"""
    random_value: "capo_payment_cryptography_data.types.zka_random_value.ZkaRandomValue"
    """<p>The random value that you receive from the encrypting party to derive the data session key.</p>"""
    initialization_vector: NotRequired[
        "capo_payment_cryptography_data.types.initialization_vector_type.InitializationVectorType"
    ]
    """<p>An input used to provide the initial state. This value must be 16 hexadecimal characters. If no value is provided, Amazon Web Services Payment Cryptography defaults it to zero.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ZkaDecryptAttributes) -> dict:
    out: dict = {}
    import capo_payment_cryptography_data.types.zka_encryption_mode

    out["Mode"] = (
        capo_payment_cryptography_data.types.zka_encryption_mode._serialize_json(
            value["mode"]
        )
    )
    out["RandomValue"] = value["random_value"]
    if "initialization_vector" in value:
        out["InitializationVector"] = value["initialization_vector"]
    return out


def _redact_sensitive(value: ZkaDecryptAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "random_value" in value:
        out["random_value"] = "*** Sensitive Data Redacted ***"
    if "initialization_vector" in value:
        out["initialization_vector"] = "*** Sensitive Data Redacted ***"
    return out
