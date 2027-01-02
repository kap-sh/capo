"""Generated from Smithy shape ``com.amazonaws.opensearch#DomainNodesStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.domain_nodes_status

DomainNodesStatusList: TypeAlias = list[
    "capo_opensearch.types.domain_nodes_status.DomainNodesStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainNodesStatusList:
    import capo_opensearch.types.domain_nodes_status

    out: DomainNodesStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.domain_nodes_status._deserialize_json(item))
    return out
