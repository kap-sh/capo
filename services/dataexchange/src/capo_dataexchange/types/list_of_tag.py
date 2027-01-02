"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfTag``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.tag

ListOfTag: TypeAlias = list["capo_dataexchange.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfTag) -> list:
    import capo_dataexchange.types.tag

    out: list = []
    for item in value:
        out.append(capo_dataexchange.types.tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ListOfTag:
    import capo_dataexchange.types.tag

    out: ListOfTag = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dataexchange.types.tag._deserialize_json(item))
    return out
