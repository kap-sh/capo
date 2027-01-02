"""Generated from Smithy shape ``com.amazonaws.auditmanager#ServiceMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.service_metadata

ServiceMetadataList: TypeAlias = list[
    "capo_auditmanager.types.service_metadata.ServiceMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceMetadataList:
    import capo_auditmanager.types.service_metadata

    out: ServiceMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_auditmanager.types.service_metadata._deserialize_json(item))
    return out
