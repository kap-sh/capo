"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyVpcConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.security_group_details_list
    import capo_elb_proxy.types.subnet_and_zone_list


class ProxyVpcConfiguration(TypedDict, closed=True):
    vpc_id: NotRequired["str"]
    """The ID of the VPC."""
    availability_zones: "capo_elb_proxy.types.subnet_and_zone_list.SubnetAndZoneList"
    """The Availability Zones used by the proxy."""
    security_groups: (
        "capo_elb_proxy.types.security_group_details_list.SecurityGroupDetailsList"
    )
    """The security groups used by the proxy."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyVpcConfiguration) -> dict:
    out: dict = {}
    if "vpc_id" in value:
        out["vpcId"] = value["vpc_id"]
    import capo_elb_proxy.types.subnet_and_zone_list

    out["availabilityZones"] = capo_elb_proxy.types.subnet_and_zone_list.serialize_cbor(
        value["availability_zones"]
    )
    import capo_elb_proxy.types.security_group_details_list

    out["securityGroups"] = (
        capo_elb_proxy.types.security_group_details_list.serialize_cbor(
            value["security_groups"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> ProxyVpcConfiguration:
    out: ProxyVpcConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("availabilityZones") is not None:
        import capo_elb_proxy.types.subnet_and_zone_list

        out["availability_zones"] = (
            capo_elb_proxy.types.subnet_and_zone_list.deserialize_cbor(
                data["availabilityZones"]
            )
        )
    else:
        out["availability_zones"] = []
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
