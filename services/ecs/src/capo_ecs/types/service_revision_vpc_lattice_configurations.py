"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceRevisionVpcLatticeConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.service_revision_vpc_lattice_configuration

ServiceRevisionVpcLatticeConfigurations: TypeAlias = list[
    "capo_ecs.types.service_revision_vpc_lattice_configuration.ServiceRevisionVpcLatticeConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceRevisionVpcLatticeConfigurations:
    import capo_ecs.types.service_revision_vpc_lattice_configuration

    out: ServiceRevisionVpcLatticeConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.service_revision_vpc_lattice_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
