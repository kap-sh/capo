"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#TranslateKeyMaterialInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.incoming_key_material
    import capo_payment_cryptography_data.types.key_check_value_algorithm
    import capo_payment_cryptography_data.types.outgoing_key_material


class TranslateKeyMaterialInput(TypedDict, closed=True):
    incoming_key_material: (
        "capo_payment_cryptography_data.types.incoming_key_material.IncomingKeyMaterial"
    )
    """<p>Parameter information of the TR31WrappedKeyBlock containing the transaction key.</p>"""
    outgoing_key_material: (
        "capo_payment_cryptography_data.types.outgoing_key_material.OutgoingKeyMaterial"
    )
    """<p>Parameter information of the wrapping key used to wrap the transaction key in the outgoing TR31WrappedKeyBlock.</p>"""
    key_check_value_algorithm: NotRequired[
        "capo_payment_cryptography_data.types.key_check_value_algorithm.KeyCheckValueAlgorithm"
    ]
    """<p>The key check value (KCV) algorithm used for calculating the KCV of the derived key.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TranslateKeyMaterialInput) -> dict:
    out: dict = {}
    import capo_payment_cryptography_data.types.incoming_key_material

    out["IncomingKeyMaterial"] = (
        capo_payment_cryptography_data.types.incoming_key_material._serialize_json(
            value["incoming_key_material"]
        )
    )
    import capo_payment_cryptography_data.types.outgoing_key_material

    out["OutgoingKeyMaterial"] = (
        capo_payment_cryptography_data.types.outgoing_key_material._serialize_json(
            value["outgoing_key_material"]
        )
    )
    if "key_check_value_algorithm" in value:
        import capo_payment_cryptography_data.types.key_check_value_algorithm

        out["KeyCheckValueAlgorithm"] = (
            capo_payment_cryptography_data.types.key_check_value_algorithm._serialize_json(
                value["key_check_value_algorithm"]
            )
        )
    return out


def _redact_sensitive(value: TranslateKeyMaterialInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "incoming_key_material" in value:
        import capo_payment_cryptography_data.types.incoming_key_material

        out["incoming_key_material"] = (
            capo_payment_cryptography_data.types.incoming_key_material._redact_sensitive(
                value["incoming_key_material"]
            )
        )
    return out
