"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfLFTags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.lf_tag

ListOfLFTags: TypeAlias = list["capo_dataexchange.types.lf_tag.LFTag"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfLFTags) -> list:
    import capo_dataexchange.types.lf_tag

    out: list = []
    for item in value:
        out.append(capo_dataexchange.types.lf_tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ListOfLFTags:
    import capo_dataexchange.types.lf_tag

    out: ListOfLFTags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dataexchange.types.lf_tag._deserialize_json(item))
    return out
