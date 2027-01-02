"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_status_code
    import capo_elb_proxy.types.proxy_status_reason_list


class ProxyStatus(TypedDict, closed=True):
    code: "capo_elb_proxy.types.proxy_status_code.ProxyStatusCode"
    """The status code of the proxy."""
    reasons: "capo_elb_proxy.types.proxy_status_reason_list.ProxyStatusReasonList"
    """The reasons for the current status of the proxy."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProxyStatus:
    out: ProxyStatus = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_elb_proxy.types.proxy_status_code

        out["code"] = capo_elb_proxy.types.proxy_status_code._deserialize_cbor(
            data["code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_elb_proxy.types.proxy_status_code.ProxyStatusCode", ""
        )
    if data.get("reasons") is not None:
        import capo_elb_proxy.types.proxy_status_reason_list

        out["reasons"] = (
            capo_elb_proxy.types.proxy_status_reason_list._deserialize_cbor(
                data["reasons"]
            )
        )
    else:
        out["reasons"] = []
    return out
