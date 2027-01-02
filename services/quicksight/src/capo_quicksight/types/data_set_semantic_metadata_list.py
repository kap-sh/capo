"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSetSemanticMetadataList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_semantic_metadata

DataSetSemanticMetadataList: TypeAlias = list[
    "capo_quicksight.types.data_set_semantic_metadata.DataSetSemanticMetadata"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSetSemanticMetadataList) -> list:
    import capo_quicksight.types.data_set_semantic_metadata

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.data_set_semantic_metadata._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> DataSetSemanticMetadataList:
    import capo_quicksight.types.data_set_semantic_metadata

    out: DataSetSemanticMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.data_set_semantic_metadata._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: DataSetSemanticMetadataList) -> list[Any]:
    import capo_quicksight.types.data_set_semantic_metadata

    return [
        capo_quicksight.types.data_set_semantic_metadata._redact_sensitive(item)
        for item in value
    ]
