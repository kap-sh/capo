"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#SymmetricEncryptionAttributes``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.encryption_mode
    import capo_payment_cryptography_data.types.initialization_vector_type
    import capo_payment_cryptography_data.types.padding_type


class SymmetricEncryptionAttributes(TypedDict, closed=True):
    mode: "capo_payment_cryptography_data.types.encryption_mode.EncryptionMode"
    """<p>The block cipher method to use for encryption.</p>"""
    initialization_vector: NotRequired[
        "capo_payment_cryptography_data.types.initialization_vector_type.InitializationVectorType"
    ]
    """<p>An input used to provide the intial state. If no value is provided, Amazon Web Services Payment Cryptography defaults it to zero.</p>"""
    padding_type: NotRequired[
        "capo_payment_cryptography_data.types.padding_type.PaddingType"
    ]
    """<p>The padding to be included with the data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SymmetricEncryptionAttributes) -> dict:
    out: dict = {}
    import capo_payment_cryptography_data.types.encryption_mode

    out["Mode"] = capo_payment_cryptography_data.types.encryption_mode._serialize_json(
        value["mode"]
    )
    if "initialization_vector" in value:
        out["InitializationVector"] = value["initialization_vector"]
    if "padding_type" in value:
        import capo_payment_cryptography_data.types.padding_type

        out["PaddingType"] = (
            capo_payment_cryptography_data.types.padding_type._serialize_json(
                value["padding_type"]
            )
        )
    return out


def _redact_sensitive(value: SymmetricEncryptionAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "initialization_vector" in value:
        out["initialization_vector"] = "*** Sensitive Data Redacted ***"
    return out
