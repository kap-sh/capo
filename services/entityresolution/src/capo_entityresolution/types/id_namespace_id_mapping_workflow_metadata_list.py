"""Generated from Smithy shape ``com.amazonaws.entityresolution#IdNamespaceIdMappingWorkflowMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.id_namespace_id_mapping_workflow_metadata

IdNamespaceIdMappingWorkflowMetadataList: TypeAlias = list[
    "capo_entityresolution.types.id_namespace_id_mapping_workflow_metadata.IdNamespaceIdMappingWorkflowMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdNamespaceIdMappingWorkflowMetadataList:
    import capo_entityresolution.types.id_namespace_id_mapping_workflow_metadata

    out: IdNamespaceIdMappingWorkflowMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_entityresolution.types.id_namespace_id_mapping_workflow_metadata._deserialize_json(
                item
            )
        )
    return out
