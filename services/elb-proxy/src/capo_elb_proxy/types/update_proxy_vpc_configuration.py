"""Generated from Smithy shape ``com.amazonaws.elbproxy#UpdateProxyVpcConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.security_group_details_list
    import capo_elb_proxy.types.subnet_details_list


class UpdateProxyVpcConfiguration(TypedDict, closed=True):
    subnets: NotRequired["capo_elb_proxy.types.subnet_details_list.SubnetDetailsList"]
    """The updated subnets for the proxy."""
    security_groups: NotRequired[
        "capo_elb_proxy.types.security_group_details_list.SecurityGroupDetailsList"
    ]
    """The updated security groups for the proxy."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateProxyVpcConfiguration) -> dict:
    out: dict = {}
    if "subnets" in value:
        import capo_elb_proxy.types.subnet_details_list

        out["subnets"] = capo_elb_proxy.types.subnet_details_list.serialize_cbor(
            value["subnets"]
        )
    if "security_groups" in value:
        import capo_elb_proxy.types.security_group_details_list

        out["securityGroups"] = (
            capo_elb_proxy.types.security_group_details_list.serialize_cbor(
                value["security_groups"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> UpdateProxyVpcConfiguration:
    out: UpdateProxyVpcConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("subnets") is not None:
        import capo_elb_proxy.types.subnet_details_list

        out["subnets"] = capo_elb_proxy.types.subnet_details_list.deserialize_cbor(
            data["subnets"]
        )
    if data.get("securityGroups") is not None:
        import capo_elb_proxy.types.security_group_details_list

        out["security_groups"] = (
            capo_elb_proxy.types.security_group_details_list.deserialize_cbor(
                data["securityGroups"]
            )
        )
    return out
