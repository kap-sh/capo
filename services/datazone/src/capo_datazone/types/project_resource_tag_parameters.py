"""Generated from Smithy shape ``com.amazonaws.datazone#ProjectResourceTagParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.resource_tag_parameter

ProjectResourceTagParameters: TypeAlias = list[
    "capo_datazone.types.resource_tag_parameter.ResourceTagParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProjectResourceTagParameters) -> list:
    import capo_datazone.types.resource_tag_parameter

    out: list = []
    for item in value:
        out.append(capo_datazone.types.resource_tag_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ProjectResourceTagParameters:
    import capo_datazone.types.resource_tag_parameter

    out: ProjectResourceTagParameters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.resource_tag_parameter._deserialize_json(item))
    return out
