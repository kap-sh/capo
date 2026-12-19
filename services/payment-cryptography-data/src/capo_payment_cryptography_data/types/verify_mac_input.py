"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#VerifyMacInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.integer_range_between4_and32
    import capo_payment_cryptography_data.types.key_arn_or_key_alias_type
    import capo_payment_cryptography_data.types.mac_attributes
    import capo_payment_cryptography_data.types.mac_type
    import capo_payment_cryptography_data.types.message_data_type


class VerifyMacInput(TypedDict, closed=True):
    key_identifier: "capo_payment_cryptography_data.types.key_arn_or_key_alias_type.KeyArnOrKeyAliasType"
    """<p>The <code>keyARN</code> of the encryption key that Amazon Web Services Payment Cryptography uses to verify MAC data.</p>"""
    message_data: (
        "capo_payment_cryptography_data.types.message_data_type.MessageDataType"
    )
    """<p>The data on for which MAC is under verification. This value must be hexBinary.</p>"""
    mac: "capo_payment_cryptography_data.types.mac_type.MacType"
    """<p>The MAC being verified.</p>"""
    verification_attributes: (
        "capo_payment_cryptography_data.types.mac_attributes.MacAttributes"
    )
    """<p>The attributes and data values to use for MAC verification within Amazon Web Services Payment Cryptography.</p>"""
    mac_length: NotRequired[
        "capo_payment_cryptography_data.types.integer_range_between4_and32.IntegerRangeBetween4And32"
    ]
    """<p>The length of the MAC. The unit and valid values depend on the MAC algorithm:</p> <ul> <li> <p> <code>ISO9797_ALGORITHM1</code>, <code>ISO9797_ALGORITHM3</code>, and <code>CMAC</code> with a TDES key: 8 or 16 hexadecimal characters.</p> </li> <li> <p> <code>CMAC</code> with an AES key: 8, 16, or 32 hexadecimal characters.</p> </li> <li> <p> <code>AS2805_4_1</code>: 8 hexadecimal characters.</p> </li> <li> <p> <code>DukptCmac</code>, <code>DukptIso9797Algorithm1</code>, and <code>DukptIso9797Algorithm3</code>:</p> <ul> <li> <p>TDES working key: 8 or 16 hexadecimal characters.</p> </li> <li> <p>AES working key: 8, 16, or 32 hexadecimal characters.</p> </li> </ul> </li> <li> <p> <code>EmvMac</code>: 4 or 8 bytes.</p> </li> <li> <p> <code>ZkaVerify</code>: 8 or 16 hexadecimal characters.</p> </li> <li> <p>HMAC: this value is currently ignored. <code>Mac</code> must be the full output of the hash algorithm: 56, 64, 96, or 128 hexadecimal characters for SHA-224, SHA-256, SHA-384, or SHA-512.</p> </li> </ul> <p>For <code>ISO9797_ALGORITHM1</code>, <code>ISO9797_ALGORITHM3</code>, <code>CMAC</code>, and <code>ZkaVerify</code>, the number of hexadecimal characters in <code>Mac</code> must equal this value.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: VerifyMacInput) -> dict:
    out: dict = {}
    out["KeyIdentifier"] = value["key_identifier"]
    out["MessageData"] = value["message_data"]
    out["Mac"] = value["mac"]
    import capo_payment_cryptography_data.types.mac_attributes

    out["VerificationAttributes"] = (
        capo_payment_cryptography_data.types.mac_attributes.serialize_json(
            value["verification_attributes"]
        )
    )
    if "mac_length" in value:
        out["MacLength"] = value["mac_length"]
    return out


def deserialize_json(data: dict) -> VerifyMacInput:
    out: VerifyMacInput = {}  # type: ignore[typeddict-item]
    if data.get("KeyIdentifier") is not None:
        out["key_identifier"] = data["KeyIdentifier"]
    else:
        out["key_identifier"] = ""
    if data.get("MessageData") is not None:
        out["message_data"] = data["MessageData"]
    else:
        out["message_data"] = ""
    if data.get("Mac") is not None:
        out["mac"] = data["Mac"]
    else:
        out["mac"] = ""
    if data.get("VerificationAttributes") is not None:
        import capo_payment_cryptography_data.types.mac_attributes

        out["verification_attributes"] = (
            capo_payment_cryptography_data.types.mac_attributes.deserialize_json(
                data["VerificationAttributes"]
            )
        )
    else:
        out["verification_attributes"] = {"$unknown": {"name": ""}}
    if data.get("MacLength") is not None:
        out["mac_length"] = data["MacLength"]
    return out


def redact_sensitive(value: VerifyMacInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message_data" in value:
        out["message_data"] = "*** Sensitive Data Redacted ***"
    if "mac" in value:
        out["mac"] = "*** Sensitive Data Redacted ***"
    if "verification_attributes" in value:
        import capo_payment_cryptography_data.types.mac_attributes

        out["verification_attributes"] = (
            capo_payment_cryptography_data.types.mac_attributes.redact_sensitive(
                value["verification_attributes"]
            )
        )
    return out
