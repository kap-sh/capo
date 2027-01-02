"""Generated from Smithy shape ``com.amazonaws.elbproxy#GetProxyUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elb_proxy.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_elb_proxy.types.amazon_resource_name
    import capo_elb_proxy.types.proxy_update_details
    import capo_elb_proxy.types.proxy_update_identifier
    import capo_elb_proxy.types.proxy_update_state


class GetProxyUpdateResponse(TypedDict, closed=True):
    proxy_arn: "capo_elb_proxy.types.amazon_resource_name.AmazonResourceName"
    """The Amazon Resource Name (ARN) of the proxy."""
    update_id: "capo_elb_proxy.types.proxy_update_identifier.ProxyUpdateIdentifier"
    """The ID of the update."""
    state: "capo_elb_proxy.types.proxy_update_state.ProxyUpdateState"
    """The state of the update."""
    details: "capo_elb_proxy.types.proxy_update_details.ProxyUpdateDetails"
    """Details about the update."""
    submitted_at: "datetime.datetime"
    """The date and time that the update was submitted."""
    validated_at: NotRequired["datetime.datetime"]
    """The date and time that the update was first successfully applied to a proxy node. This value is absent until the update is valid."""
    completed_at: NotRequired["datetime.datetime"]
    """The date and time that the update's propagation status became `complete`, `failed`, or `cancelled`. This value is absent while the update is `in-progress` or `skipped`."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetProxyUpdateResponse:
    out: GetProxyUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("proxyArn") is not None:
        out["proxy_arn"] = data["proxyArn"]
    else:
        out["proxy_arn"] = ""
    if data.get("updateId") is not None:
        out["update_id"] = data["updateId"]
    else:
        out["update_id"] = ""
    if data.get("state") is not None:
        import capo_elb_proxy.types.proxy_update_state

        out["state"] = capo_elb_proxy.types.proxy_update_state._deserialize_cbor(
            data["state"]
        )
    else:
        raise DeserializationError("GetProxyUpdateResponse.state required")
    if data.get("details") is not None:
        import capo_elb_proxy.types.proxy_update_details

        out["details"] = capo_elb_proxy.types.proxy_update_details._deserialize_cbor(
            data["details"]
        )
    else:
        out["details"] = {"$unknown": {"name": ""}}
    if data.get("submittedAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["submitted_at"] = capo_elb_proxy.types._prelude.timestamp._deserialize_cbor(
            data["submittedAt"]
        )
    else:
        import datetime

        out["submitted_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("validatedAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["validated_at"] = capo_elb_proxy.types._prelude.timestamp._deserialize_cbor(
            data["validatedAt"]
        )
    if data.get("completedAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["completed_at"] = capo_elb_proxy.types._prelude.timestamp._deserialize_cbor(
            data["completedAt"]
        )
    return out
