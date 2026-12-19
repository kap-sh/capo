"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#VPCFlowLogTagFieldSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.vpc_flow_log_tag_field_specification

VPCFlowLogTagFieldSpecifications: TypeAlias = list[
    "capo_observabilityadmin.types.vpc_flow_log_tag_field_specification.VPCFlowLogTagFieldSpecification"
]


# --- restJson1 ser/de ---
def serialize_json(value: VPCFlowLogTagFieldSpecifications) -> list:
    import capo_observabilityadmin.types.vpc_flow_log_tag_field_specification

    out: list = []
    for item in value:
        out.append(
            capo_observabilityadmin.types.vpc_flow_log_tag_field_specification.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> VPCFlowLogTagFieldSpecifications:
    import capo_observabilityadmin.types.vpc_flow_log_tag_field_specification

    out: VPCFlowLogTagFieldSpecifications = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.vpc_flow_log_tag_field_specification.deserialize_json(
                item
            )
        )
    return out
