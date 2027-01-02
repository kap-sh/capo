"""Generated from Smithy shape ``com.amazonaws.datazone#RequiredMetadataFormList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.metadata_form_reference

RequiredMetadataFormList: TypeAlias = list[
    "capo_datazone.types.metadata_form_reference.MetadataFormReference"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RequiredMetadataFormList) -> list:
    import capo_datazone.types.metadata_form_reference

    out: list = []
    for item in value:
        out.append(capo_datazone.types.metadata_form_reference._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RequiredMetadataFormList:
    import capo_datazone.types.metadata_form_reference

    out: RequiredMetadataFormList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.metadata_form_reference._deserialize_json(item))
    return out
