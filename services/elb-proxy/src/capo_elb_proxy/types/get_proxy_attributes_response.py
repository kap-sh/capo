"""Generated from Smithy shape ``com.amazonaws.elbproxy#GetProxyAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_attribute_details_list


class GetProxyAttributesResponse(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_elb_proxy.types.proxy_attribute_details_list.ProxyAttributeDetailsList"
    ]
    """The attributes for the proxy."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetProxyAttributesResponse) -> dict:
    out: dict = {}
    if "attributes" in value:
        import capo_elb_proxy.types.proxy_attribute_details_list

        out["attributes"] = (
            capo_elb_proxy.types.proxy_attribute_details_list.serialize_cbor(
                value["attributes"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> GetProxyAttributesResponse:
    out: GetProxyAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_elb_proxy.types.proxy_attribute_details_list

        out["attributes"] = (
            capo_elb_proxy.types.proxy_attribute_details_list.deserialize_cbor(
                data["attributes"]
            )
        )
    return out
