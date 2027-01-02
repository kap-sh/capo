"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVerifiedAccessEndpointRdsOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.modify_verified_access_endpoint_subnet_id_list
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_endpoint_port_number


class ModifyVerifiedAccessEndpointRdsOptions(TypedDict, closed=True):
    subnet_ids: NotRequired[
        "capo_ec2.types.modify_verified_access_endpoint_subnet_id_list.ModifyVerifiedAccessEndpointSubnetIdList"
    ]
    """<p>The IDs of the subnets.</p>"""
    port: NotRequired[
        "capo_ec2.types.verified_access_endpoint_port_number.VerifiedAccessEndpointPortNumber"
    ]
    """<p>The port.</p>"""
    rds_endpoint: NotRequired["capo_ec2.types.string.String"]
    """<p>The RDS endpoint.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyVerifiedAccessEndpointRdsOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "subnet_ids" in value:
        import capo_ec2.types.modify_verified_access_endpoint_subnet_id_list

        capo_ec2.types.modify_verified_access_endpoint_subnet_id_list._serialize_ec2_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetId"
        )
    if "port" in value:
        pairs.append((f"{key_prefix}Port", str(value["port"])))
    if "rds_endpoint" in value:
        pairs.append((f"{key_prefix}RdsEndpoint", str(value["rds_endpoint"])))
