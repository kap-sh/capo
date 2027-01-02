"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfNodeInterfaceMappingCreateRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.node_interface_mapping_create_request

__listOfNodeInterfaceMappingCreateRequest: TypeAlias = list[
    "capo_medialive.types.node_interface_mapping_create_request.NodeInterfaceMappingCreateRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfNodeInterfaceMappingCreateRequest) -> list:
    import capo_medialive.types.node_interface_mapping_create_request

    out: list = []
    for item in value:
        out.append(
            capo_medialive.types.node_interface_mapping_create_request._serialize_json(
                item
            )
        )
    return out
