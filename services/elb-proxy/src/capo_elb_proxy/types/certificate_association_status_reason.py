"""Generated from Smithy shape ``com.amazonaws.elbproxy#CertificateAssociationStatusReason``."""

from typing_extensions import NotRequired, TypedDict


class CertificateAssociationStatusReason(TypedDict, closed=True):
    code: "str"
    """The status reason code."""
    message: NotRequired["str"]
    """The status reason message."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CertificateAssociationStatusReason) -> dict:
    out: dict = {}
    out["code"] = value["code"]
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> CertificateAssociationStatusReason:
    out: CertificateAssociationStatusReason = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    else:
        out["code"] = ""
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
