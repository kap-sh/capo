"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#NeighborDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.neighbor_connection_detail

NeighborDetailsList: TypeAlias = list[
    "capo_application_discovery_service.types.neighbor_connection_detail.NeighborConnectionDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NeighborDetailsList:
    import capo_application_discovery_service.types.neighbor_connection_detail

    out: NeighborDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.neighbor_connection_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
