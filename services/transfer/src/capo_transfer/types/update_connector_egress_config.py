"""Generated from Smithy shape ``com.amazonaws.transfer#UpdateConnectorEgressConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transfer.errors import SerializationError
from capo_transfer.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_transfer.types.update_connector_vpc_lattice_egress_config


class UpdateConnectorEgressConfigVpcLatticeMember(TypedDict, closed=True):
    VpcLattice: "capo_transfer.types.update_connector_vpc_lattice_egress_config.UpdateConnectorVpcLatticeEgressConfig"


UpdateConnectorEgressConfig: TypeAlias = (
    UpdateConnectorEgressConfigVpcLatticeMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateConnectorEgressConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdateConnectorEgressConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "VpcLattice" in value:
        import capo_transfer.types.update_connector_vpc_lattice_egress_config

        return {
            "VpcLattice": capo_transfer.types.update_connector_vpc_lattice_egress_config._serialize_aws_json_1_1(
                value["VpcLattice"]
            )
        }
    else:
        raise SerializationError("UpdateConnectorEgressConfig: no variant present")
