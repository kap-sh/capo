"""Generated from Smithy shape ``com.amazonaws.context#EncryptionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.arn_string
    import capo_context.types.encryption_mode


class EncryptionConfig(TypedDict, closed=True):
    encryption_mode: "capo_context.types.encryption_mode.EncryptionMode"
    """<p>How the agent context's stored data is encrypted. Always present on the resource.</p> <p>Valid values:</p> <ul> <li> <p> <code>AWS_OWNED</code> - Encrypted with an AWS owned key.</p> </li> <li> <p> <code>CUSTOMER_MANAGED</code> - Encrypted with the AWS KMS customer managed key that <code>keyArn</code> specifies.</p> </li> </ul>"""
    key_arn: NotRequired["capo_context.types.arn_string.ArnString"]
    """<p>The ARN of the AWS KMS customer managed key that encrypts the agent context when <code>encryptionMode</code> is <code>CUSTOMER_MANAGED</code>. Absent for <code>AWS_OWNED</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EncryptionConfig) -> dict:
    out: dict = {}
    import capo_context.types.encryption_mode

    out["encryptionMode"] = capo_context.types.encryption_mode.serialize_cbor(
        value["encryption_mode"]
    )
    if "key_arn" in value:
        out["keyArn"] = value["key_arn"]
    return out


def deserialize_cbor(data: dict) -> EncryptionConfig:
    out: EncryptionConfig = {}  # type: ignore[typeddict-item]
    if data.get("encryptionMode") is not None:
        import capo_context.types.encryption_mode

        out["encryption_mode"] = capo_context.types.encryption_mode.deserialize_cbor(
            data["encryptionMode"]
        )
    else:
        import typing

        out["encryption_mode"] = typing.cast(
            "capo_context.types.encryption_mode.EncryptionMode", ""
        )
    if data.get("keyArn") is not None:
        out["key_arn"] = data["keyArn"]
    return out
