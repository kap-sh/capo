"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyUpdateDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_elb_proxy.errors import DeserializationError
from capo_elb_proxy.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_elb_proxy.types.proxy_configuration_update_details


class ProxyUpdateDetailsConfigurationMember(TypedDict, closed=True):
    configuration: "capo_elb_proxy.types.proxy_configuration_update_details.ProxyConfigurationUpdateDetails"


ProxyUpdateDetails: TypeAlias = (
    ProxyUpdateDetailsConfigurationMember | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProxyUpdateDetails:
    if data.get("configuration") is not None:
        import capo_elb_proxy.types.proxy_configuration_update_details

        return {
            "configuration": capo_elb_proxy.types.proxy_configuration_update_details._deserialize_cbor(
                data["configuration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ProxyUpdateDetails: no recognized variant key")
