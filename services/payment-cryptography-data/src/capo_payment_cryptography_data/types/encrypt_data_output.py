"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#EncryptDataOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.cipher_text_type
    import capo_payment_cryptography_data.types.key_arn
    import capo_payment_cryptography_data.types.key_check_value
    import capo_payment_cryptography_data.types.zka_random_value


class EncryptDataOutput(TypedDict, closed=True):
    key_arn: "capo_payment_cryptography_data.types.key_arn.KeyArn"
    """<p>The <code>keyARN</code> of the encryption key that Amazon Web Services Payment Cryptography uses for plaintext encryption.</p>"""
    key_check_value: NotRequired[
        "capo_payment_cryptography_data.types.key_check_value.KeyCheckValue"
    ]
    """<p>The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.</p> <p>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification.</p>"""
    cipher_text: "capo_payment_cryptography_data.types.cipher_text_type.CipherTextType"
    """<p>The encrypted ciphertext.</p>"""
    random_value: NotRequired[
        "capo_payment_cryptography_data.types.zka_random_value.ZkaRandomValue"
    ]
    """<p>This is the random value used to derive the data session key. Amazon Web Services Payment Cryptography returns it only when <code>EncryptionAttributes</code> is <code>ZkaEncrypt</code>. If you provided a <code>RandomValue</code> in the request, this is the same value.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EncryptDataOutput) -> dict:
    out: dict = {}
    out["KeyArn"] = value["key_arn"]
    if "key_check_value" in value:
        out["KeyCheckValue"] = value["key_check_value"]
    out["CipherText"] = value["cipher_text"]
    if "random_value" in value:
        out["RandomValue"] = value["random_value"]
    return out


def deserialize_json(data: dict) -> EncryptDataOutput:
    out: EncryptDataOutput = {}  # type: ignore[typeddict-item]
    if data.get("KeyArn") is not None:
        out["key_arn"] = data["KeyArn"]
    else:
        out["key_arn"] = ""
    if data.get("KeyCheckValue") is not None:
        out["key_check_value"] = data["KeyCheckValue"]
    if data.get("CipherText") is not None:
        out["cipher_text"] = data["CipherText"]
    else:
        out["cipher_text"] = ""
    if data.get("RandomValue") is not None:
        out["random_value"] = data["RandomValue"]
    return out


def redact_sensitive(value: EncryptDataOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cipher_text" in value:
        out["cipher_text"] = "*** Sensitive Data Redacted ***"
    if "random_value" in value:
        out["random_value"] = "*** Sensitive Data Redacted ***"
    return out
