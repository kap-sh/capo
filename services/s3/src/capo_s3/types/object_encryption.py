"""Generated from Smithy shape ``com.amazonaws.s3#ObjectEncryption``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement
from capo_s3.errors import SerializationError
from capo_s3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_s3.types.ssekms_encryption


class ObjectEncryptionSSEKMSMember(TypedDict, closed=True):
    SSEKMS: "capo_s3.types.ssekms_encryption.SSEKMSEncryption"


ObjectEncryption: TypeAlias = ObjectEncryptionSSEKMSMember | UnknownUnionMember


# --- restXml ser/de ---
def _serialize_xml(value: ObjectEncryption, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "$unknown" in value:
        raise SerializationError(
            f"ObjectEncryption: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "SSEKMS" in value:
        import capo_s3.types.ssekms_encryption

        capo_s3.types.ssekms_encryption._serialize_xml(value["SSEKMS"], el, "SSE-KMS")
    else:
        raise SerializationError("ObjectEncryption: no variant present")


def _redact_sensitive(value: ObjectEncryption) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "SSEKMS" in value:
        import capo_s3.types.ssekms_encryption

        out["SSEKMS"] = capo_s3.types.ssekms_encryption._redact_sensitive(
            value["SSEKMS"]
        )
    return out
