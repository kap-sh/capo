"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#GenerateAs2805KekValidationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.as2805_kek_validation_type
    import capo_payment_cryptography_data.types.key_arn_or_key_alias_type
    import capo_payment_cryptography_data.types.random_key_send_variant_mask


class GenerateAs2805KekValidationInput(TypedDict, closed=True):
    key_identifier: "capo_payment_cryptography_data.types.key_arn_or_key_alias_type.KeyArnOrKeyAliasType"
    """<p>The <code>keyARN</code> of sending KEK that Amazon Web Services Payment Cryptography uses for node-to-node initialization</p>"""
    kek_validation_type: "capo_payment_cryptography_data.types.as2805_kek_validation_type.As2805KekValidationType"
    """<p>Defines whether to generate a KEK validation request or KEK validation response for node-to-node initialization.</p>"""
    random_key_send_variant_mask: "capo_payment_cryptography_data.types.random_key_send_variant_mask.RandomKeySendVariantMask"
    """<p>The key variant to use for generating a random key for KEK validation during node-to-node initialization.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GenerateAs2805KekValidationInput) -> dict:
    out: dict = {}
    out["KeyIdentifier"] = value["key_identifier"]
    import capo_payment_cryptography_data.types.as2805_kek_validation_type

    out["KekValidationType"] = (
        capo_payment_cryptography_data.types.as2805_kek_validation_type._serialize_json(
            value["kek_validation_type"]
        )
    )
    import capo_payment_cryptography_data.types.random_key_send_variant_mask

    out["RandomKeySendVariantMask"] = (
        capo_payment_cryptography_data.types.random_key_send_variant_mask._serialize_json(
            value["random_key_send_variant_mask"]
        )
    )
    return out


def _redact_sensitive(value: GenerateAs2805KekValidationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "kek_validation_type" in value:
        import capo_payment_cryptography_data.types.as2805_kek_validation_type

        out["kek_validation_type"] = (
            capo_payment_cryptography_data.types.as2805_kek_validation_type._redact_sensitive(
                value["kek_validation_type"]
            )
        )
    return out
