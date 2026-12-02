"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyUpdateStateReasonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_update_state_reason

ProxyUpdateStateReasonList: TypeAlias = list[
    "capo_elb_proxy.types.proxy_update_state_reason.ProxyUpdateStateReason"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyUpdateStateReasonList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> ProxyUpdateStateReasonList:
    return [item for item in data if item is not None]
