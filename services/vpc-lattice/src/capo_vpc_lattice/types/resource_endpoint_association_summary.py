"""Generated from Smithy shape ``com.amazonaws.vpclattice#ResourceEndpointAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.account_id
    import capo_vpc_lattice.types.payer_responsibility_list
    import capo_vpc_lattice.types.resource_configuration_arn
    import capo_vpc_lattice.types.resource_configuration_id
    import capo_vpc_lattice.types.resource_configuration_name
    import capo_vpc_lattice.types.resource_endpoint_association_arn
    import capo_vpc_lattice.types.resource_endpoint_association_id
    import capo_vpc_lattice.types.timestamp
    import capo_vpc_lattice.types.vpc_endpoint_id
    import capo_vpc_lattice.types.vpc_endpoint_owner


class ResourceEndpointAssociationSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_vpc_lattice.types.resource_endpoint_association_id.ResourceEndpointAssociationId"
    ]
    """<p>The ID of the VPC endpoint association.</p>"""
    arn: NotRequired[
        "capo_vpc_lattice.types.resource_endpoint_association_arn.ResourceEndpointAssociationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the VPC endpoint association.</p>"""
    resource_configuration_id: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_id.ResourceConfigurationId"
    ]
    """<p>The ID of the resource configuration.</p>"""
    resource_configuration_arn: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_arn.ResourceConfigurationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource configuration.</p>"""
    resource_configuration_name: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_name.ResourceConfigurationName"
    ]
    """<p>The name of the resource configuration.</p>"""
    vpc_endpoint_id: NotRequired["capo_vpc_lattice.types.vpc_endpoint_id.VpcEndpointId"]
    """<p>The ID of the VPC endpoint.</p>"""
    vpc_endpoint_owner: NotRequired[
        "capo_vpc_lattice.types.vpc_endpoint_owner.VpcEndpointOwner"
    ]
    """<p>The owner of the VPC endpoint.</p>"""
    created_by: NotRequired["capo_vpc_lattice.types.account_id.AccountId"]
    """<p>The account that created the association.</p>"""
    created_at: NotRequired["capo_vpc_lattice.types.timestamp.Timestamp"]
    """<p>The date and time that the VPC endpoint association was created, in ISO-8601 format.</p>"""
    payer_responsibility: NotRequired[
        "capo_vpc_lattice.types.payer_responsibility_list.PayerResponsibilityList"
    ]
    """<p>Who pays for each category of charges on the VPC endpoint association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceEndpointAssociationSummary:
    out: ResourceEndpointAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("resourceConfigurationId") is not None:
        out["resource_configuration_id"] = data["resourceConfigurationId"]
    if data.get("resourceConfigurationArn") is not None:
        out["resource_configuration_arn"] = data["resourceConfigurationArn"]
    if data.get("resourceConfigurationName") is not None:
        out["resource_configuration_name"] = data["resourceConfigurationName"]
    if data.get("vpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["vpcEndpointId"]
    if data.get("vpcEndpointOwner") is not None:
        out["vpc_endpoint_owner"] = data["vpcEndpointOwner"]
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("createdAt") is not None:
        import capo_vpc_lattice.types.timestamp

        out["created_at"] = capo_vpc_lattice.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("payerResponsibility") is not None:
        import capo_vpc_lattice.types.payer_responsibility_list

        out["payer_responsibility"] = (
            capo_vpc_lattice.types.payer_responsibility_list._deserialize_json(
                data["payerResponsibility"]
            )
        )
    return out
