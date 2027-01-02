"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyVpcUserConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.security_group_details_list
    import capo_elb_proxy.types.subnet_details_list


class ProxyVpcUserConfiguration(TypedDict, closed=True):
    subnets: "capo_elb_proxy.types.subnet_details_list.SubnetDetailsList"
    """The subnets used by the proxy."""
    security_groups: (
        "capo_elb_proxy.types.security_group_details_list.SecurityGroupDetailsList"
    )
    """The security groups used by the proxy."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProxyVpcUserConfiguration) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.subnet_details_list

    out["subnets"] = capo_elb_proxy.types.subnet_details_list._serialize_cbor(
        value["subnets"]
    )
    import capo_elb_proxy.types.security_group_details_list

    out["securityGroups"] = (
        capo_elb_proxy.types.security_group_details_list._serialize_cbor(
            value["security_groups"]
        )
    )
    return out
