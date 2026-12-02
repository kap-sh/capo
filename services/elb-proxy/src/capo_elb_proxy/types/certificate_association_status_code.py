"""Generated from Smithy shape ``com.amazonaws.elbproxy#CertificateAssociationStatusCode``."""

from typing import Literal, TypeAlias, cast

"""The status code of a certificate association."""
CertificateAssociationStatusCode: TypeAlias = Literal[
    "associate-in-progress",
    "active",
    "associate-failed",
    "disassociate-in-progress",
    "disassociated",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CertificateAssociationStatusCode) -> str:
    return value


def deserialize_cbor(data: str) -> CertificateAssociationStatusCode:
    return cast(CertificateAssociationStatusCode, data)
