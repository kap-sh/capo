"""Generated from Smithy shape ``com.amazonaws.opensearch#DomainStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.domain_status

DomainStatusList: TypeAlias = list["capo_opensearch.types.domain_status.DomainStatus"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainStatusList:
    import capo_opensearch.types.domain_status

    out: DomainStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.domain_status._deserialize_json(item))
    return out
