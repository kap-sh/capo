"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyStatusReason``."""

from typing_extensions import NotRequired, TypedDict


class ProxyStatusReason(TypedDict, closed=True):
    code: "str"
    """The status reason code."""
    target: NotRequired["str"]
    """The target resource of the status reason."""
    message: NotRequired["str"]
    """The status reason message."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyStatusReason) -> dict:
    out: dict = {}
    out["code"] = value["code"]
    if "target" in value:
        out["target"] = value["target"]
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> ProxyStatusReason:
    out: ProxyStatusReason = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    else:
        out["code"] = ""
    if data.get("target") is not None:
        out["target"] = data["target"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
