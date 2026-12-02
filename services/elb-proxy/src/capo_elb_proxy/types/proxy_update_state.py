"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyUpdateState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_update_propagation_status
    import capo_elb_proxy.types.proxy_update_state_reason_list
    import capo_elb_proxy.types.proxy_update_validation_status


class ProxyUpdateState(TypedDict, closed=True):
    validation_status: "capo_elb_proxy.types.proxy_update_validation_status.ProxyUpdateValidationStatus"
    """Whether the configuration submitted with the update works. An update is valid once it is successfully applied to at least one proxy node."""
    propagation_status: "capo_elb_proxy.types.proxy_update_propagation_status.ProxyUpdatePropagationStatus"
    """Whether the configuration submitted with the update was applied to all proxy nodes."""
    reasons: NotRequired[
        "capo_elb_proxy.types.proxy_update_state_reason_list.ProxyUpdateStateReasonList"
    ]
    """The reasons for the current state of the update."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyUpdateState) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_update_validation_status

    out["validationStatus"] = (
        capo_elb_proxy.types.proxy_update_validation_status.serialize_cbor(
            value["validation_status"]
        )
    )
    import capo_elb_proxy.types.proxy_update_propagation_status

    out["propagationStatus"] = (
        capo_elb_proxy.types.proxy_update_propagation_status.serialize_cbor(
            value["propagation_status"]
        )
    )
    if "reasons" in value:
        import capo_elb_proxy.types.proxy_update_state_reason_list

        out["reasons"] = (
            capo_elb_proxy.types.proxy_update_state_reason_list.serialize_cbor(
                value["reasons"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> ProxyUpdateState:
    out: ProxyUpdateState = {}  # type: ignore[typeddict-item]
    if data.get("validationStatus") is not None:
        import capo_elb_proxy.types.proxy_update_validation_status

        out["validation_status"] = (
            capo_elb_proxy.types.proxy_update_validation_status.deserialize_cbor(
                data["validationStatus"]
            )
        )
    else:
        import typing

        out["validation_status"] = typing.cast(
            "capo_elb_proxy.types.proxy_update_validation_status.ProxyUpdateValidationStatus",
            "",
        )
    if data.get("propagationStatus") is not None:
        import capo_elb_proxy.types.proxy_update_propagation_status

        out["propagation_status"] = (
            capo_elb_proxy.types.proxy_update_propagation_status.deserialize_cbor(
                data["propagationStatus"]
            )
        )
    else:
        import typing

        out["propagation_status"] = typing.cast(
            "capo_elb_proxy.types.proxy_update_propagation_status.ProxyUpdatePropagationStatus",
            "",
        )
    if data.get("reasons") is not None:
        import capo_elb_proxy.types.proxy_update_state_reason_list

        out["reasons"] = (
            capo_elb_proxy.types.proxy_update_state_reason_list.deserialize_cbor(
                data["reasons"]
            )
        )
    return out
