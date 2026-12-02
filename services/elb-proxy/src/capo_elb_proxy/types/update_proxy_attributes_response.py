"""Generated from Smithy shape ``com.amazonaws.elbproxy#UpdateProxyAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_attribute_details_list


class UpdateProxyAttributesResponse(TypedDict, closed=True):
    attributes: (
        "capo_elb_proxy.types.proxy_attribute_details_list.ProxyAttributeDetailsList"
    )
    """The attributes for the proxy after the update."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateProxyAttributesResponse) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.proxy_attribute_details_list

    out["attributes"] = (
        capo_elb_proxy.types.proxy_attribute_details_list.serialize_cbor(
            value["attributes"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> UpdateProxyAttributesResponse:
    out: UpdateProxyAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_elb_proxy.types.proxy_attribute_details_list

        out["attributes"] = (
            capo_elb_proxy.types.proxy_attribute_details_list.deserialize_cbor(
                data["attributes"]
            )
        )
    else:
        out["attributes"] = []
    return out
