"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#AsymmetricEncryptionAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.padding_type


class AsymmetricEncryptionAttributes(TypedDict, closed=True):
    padding_type: NotRequired[
        "capo_payment_cryptography_data.types.padding_type.PaddingType"
    ]
    """<p>The padding to be included with the data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AsymmetricEncryptionAttributes) -> dict:
    out: dict = {}
    if "padding_type" in value:
        import capo_payment_cryptography_data.types.padding_type

        out["PaddingType"] = (
            capo_payment_cryptography_data.types.padding_type._serialize_json(
                value["padding_type"]
            )
        )
    return out
