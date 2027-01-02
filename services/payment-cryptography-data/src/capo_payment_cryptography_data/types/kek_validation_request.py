"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#KekValidationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.random_key_max_length
    import capo_payment_cryptography_data.types.symmetric_key_algorithm


class KekValidationRequest(TypedDict, closed=True):
    derive_key_algorithm: "capo_payment_cryptography_data.types.symmetric_key_algorithm.SymmetricKeyAlgorithm"
    """<p>The key derivation algorithm to use for generating a KEK validation request.</p>"""
    random_key_max_length: NotRequired[
        "capo_payment_cryptography_data.types.random_key_max_length.RandomKeyMaxLength"
    ]
    """<p>The maximum length of the random key to generate for a KEK validation request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KekValidationRequest) -> dict:
    out: dict = {}
    import capo_payment_cryptography_data.types.symmetric_key_algorithm

    out["DeriveKeyAlgorithm"] = (
        capo_payment_cryptography_data.types.symmetric_key_algorithm._serialize_json(
            value["derive_key_algorithm"]
        )
    )
    if "random_key_max_length" in value:
        import capo_payment_cryptography_data.types.random_key_max_length

        out["RandomKeyMaxLength"] = (
            capo_payment_cryptography_data.types.random_key_max_length._serialize_json(
                value["random_key_max_length"]
            )
        )
    return out
