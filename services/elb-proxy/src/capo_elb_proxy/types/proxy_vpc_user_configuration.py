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
def serialize_cbor(value: ProxyVpcUserConfiguration) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.subnet_details_list

    out["subnets"] = capo_elb_proxy.types.subnet_details_list.serialize_cbor(
        value["subnets"]
    )
    import capo_elb_proxy.types.security_group_details_list

    out["securityGroups"] = (
        capo_elb_proxy.types.security_group_details_list.serialize_cbor(
            value["security_groups"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> ProxyVpcUserConfiguration:
    out: ProxyVpcUserConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("subnets") is not None:
        import capo_elb_proxy.types.subnet_details_list

        out["subnets"] = capo_elb_proxy.types.subnet_details_list.deserialize_cbor(
            data["subnets"]
        )
    else:
        out["subnets"] = []
    if data.get("securityGroups") is not None:
        import capo_elb_proxy.types.security_group_details_list

        out["security_groups"] = (
            capo_elb_proxy.types.security_group_details_list.deserialize_cbor(
                data["securityGroups"]
            )
        )
    else:
        out["security_groups"] = []
    return out
