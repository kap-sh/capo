"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#SetIpAddressTypeOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.ip_address_type


class SetIpAddressTypeOutput(TypedDict, closed=True):
    ip_address_type: NotRequired[
        "capo_elastic_load_balancing_v2.types.ip_address_type.IpAddressType"
    ]
    """<p>The IP address type.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SetIpAddressTypeOutput:
    out: SetIpAddressTypeOutput = {}  # type: ignore[typeddict-item]
    child_ip_address_type = el.find("IpAddressType")
    if child_ip_address_type is not None:
        import capo_elastic_load_balancing_v2.types.ip_address_type

        out["ip_address_type"] = (
            capo_elastic_load_balancing_v2.types.ip_address_type._deserialize_query(
                child_ip_address_type
            )
        )
    return out
