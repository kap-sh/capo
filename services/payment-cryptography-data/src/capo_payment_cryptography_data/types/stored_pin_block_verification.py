"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#StoredPinBlockVerification``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.encrypted_pin_block_type
    import capo_payment_cryptography_data.types.pin_block_format_for_pin_data


class StoredPinBlockVerification(TypedDict, closed=True):
    encrypted_pin_block: "capo_payment_cryptography_data.types.encrypted_pin_block_type.EncryptedPinBlockType"
    """<p>The encrypted PIN block to compare against, encrypted under the key identified by <code>VerificationKeyIdentifier</code>.</p>"""
    pin_block_format: "capo_payment_cryptography_data.types.pin_block_format_for_pin_data.PinBlockFormatForPinData"
    """<p>The PIN block format of the stored encrypted PIN block. Must be <code>ISO_FORMAT_0</code>, <code>ISO_FORMAT_3</code>, or <code>ISO_FORMAT_4</code>. It can differ from the <code>PinBlockFormat</code> value specified in the <code>VerifyPinData</code> request.</p> <note> <p>If the PAN is 12 digits and you compare an <code>ISO_FORMAT_4</code> PIN block with an <code>ISO_FORMAT_0</code> or <code>ISO_FORMAT_3</code> PIN block, Amazon Web Services Payment Cryptography derives the <code>ISO_FORMAT_0</code> or <code>ISO_FORMAT_3</code> PAN digits from the full PAN as specified in ISO 9564-1. For this comparison, specify the 12-digit PAN, and build the <code>ISO_FORMAT_0</code> or <code>ISO_FORMAT_3</code> PIN block with a 0 followed by the first 11 digits of the PAN as its PAN field. To build it with <code>GeneratePinData</code>, specify that 12-digit value as the <code>PrimaryAccountNumber</code>. If the <code>ISO_FORMAT_0</code> or <code>ISO_FORMAT_3</code> PIN block was built from the 12-digit PAN as provided, the result is not reliable: the comparison usually fails with a PIN verification failure (<code>VerificationFailedException</code>), and for some PANs a PIN other than the one in the PIN block can verify. Do not compare such PIN blocks. This issue doesn't affect PANs of 13 to 19 digits.</p> </note>"""


# --- restJson1 ser/de ---
def serialize_json(value: StoredPinBlockVerification) -> dict:
    out: dict = {}
    out["EncryptedPinBlock"] = value["encrypted_pin_block"]
    import capo_payment_cryptography_data.types.pin_block_format_for_pin_data

    out["PinBlockFormat"] = (
        capo_payment_cryptography_data.types.pin_block_format_for_pin_data.serialize_json(
            value["pin_block_format"]
        )
    )
    return out


def deserialize_json(data: dict) -> StoredPinBlockVerification:
    out: StoredPinBlockVerification = {}  # type: ignore[typeddict-item]
    if data.get("EncryptedPinBlock") is not None:
        out["encrypted_pin_block"] = data["EncryptedPinBlock"]
    else:
        out["encrypted_pin_block"] = ""
    if data.get("PinBlockFormat") is not None:
        import capo_payment_cryptography_data.types.pin_block_format_for_pin_data

        out["pin_block_format"] = (
            capo_payment_cryptography_data.types.pin_block_format_for_pin_data.deserialize_json(
                data["PinBlockFormat"]
            )
        )
    else:
        import typing

        out["pin_block_format"] = typing.cast(
            "capo_payment_cryptography_data.types.pin_block_format_for_pin_data.PinBlockFormatForPinData",
            "",
        )
    return out


def redact_sensitive(value: StoredPinBlockVerification) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "encrypted_pin_block" in value:
        out["encrypted_pin_block"] = "*** Sensitive Data Redacted ***"
    return out
