"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#ZkaEncryptAttributes``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.initialization_vector_type
    import capo_payment_cryptography_data.types.zka_encryption_mode
    import capo_payment_cryptography_data.types.zka_random_value


class ZkaEncryptAttributes(TypedDict, closed=True):
    mode: "capo_payment_cryptography_data.types.zka_encryption_mode.ZkaEncryptionMode"
    """<p>The block cipher method to use for encryption.</p>"""
    random_value: NotRequired[
        "capo_payment_cryptography_data.types.zka_random_value.ZkaRandomValue"
    ]
    """<p>The random value to derive the data session key. If no value is provided, Amazon Web Services Payment Cryptography generates one and returns it in the response.</p>"""
    initialization_vector: NotRequired[
        "capo_payment_cryptography_data.types.initialization_vector_type.InitializationVectorType"
    ]
    """<p>An input used to provide the initial state. This value must be 16 hexadecimal characters. If no value is provided, Amazon Web Services Payment Cryptography defaults it to zero.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ZkaEncryptAttributes) -> dict:
    out: dict = {}
    import capo_payment_cryptography_data.types.zka_encryption_mode

    out["Mode"] = (
        capo_payment_cryptography_data.types.zka_encryption_mode._serialize_json(
            value["mode"]
        )
    )
    if "random_value" in value:
        out["RandomValue"] = value["random_value"]
    if "initialization_vector" in value:
        out["InitializationVector"] = value["initialization_vector"]
    return out


def _redact_sensitive(value: ZkaEncryptAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "random_value" in value:
        out["random_value"] = "*** Sensitive Data Redacted ***"
    if "initialization_vector" in value:
        out["initialization_vector"] = "*** Sensitive Data Redacted ***"
    return out
