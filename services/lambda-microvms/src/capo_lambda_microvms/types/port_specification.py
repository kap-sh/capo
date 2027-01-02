"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#PortSpecification``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_lambda_microvms.errors import SerializationError
from capo_lambda_microvms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_lambda_microvms.types.port_number
    import capo_lambda_microvms.types.port_range


class PortSpecificationPortMember(TypedDict, closed=True):
    port: "capo_lambda_microvms.types.port_number.PortNumber"


class PortSpecificationRangeMember(TypedDict, closed=True):
    range: "capo_lambda_microvms.types.port_range.PortRange"


class PortSpecificationAllPortsMember(TypedDict, closed=True):
    allPorts: "None"


PortSpecification: TypeAlias = (
    PortSpecificationPortMember
    | PortSpecificationRangeMember
    | PortSpecificationAllPortsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PortSpecification) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PortSpecification: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "port" in value:
        return {"port": value["port"]}
    elif "range" in value:
        import capo_lambda_microvms.types.port_range

        return {
            "range": capo_lambda_microvms.types.port_range._serialize_json(
                value["range"]
            )
        }
    elif "allPorts" in value:
        return {"allPorts": {}}
    else:
        raise SerializationError("PortSpecification: no variant present")
