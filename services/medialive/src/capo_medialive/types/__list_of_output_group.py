"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfOutputGroup``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.output_group

__listOfOutputGroup: TypeAlias = list["capo_medialive.types.output_group.OutputGroup"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfOutputGroup) -> list:
    import capo_medialive.types.output_group

    out: list = []
    for item in value:
        out.append(capo_medialive.types.output_group._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfOutputGroup:
    import capo_medialive.types.output_group

    out: __listOfOutputGroup = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.output_group._deserialize_json(item))
    return out
