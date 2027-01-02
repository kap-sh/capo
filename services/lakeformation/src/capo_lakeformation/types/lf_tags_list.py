"""Generated from Smithy shape ``com.amazonaws.lakeformation#LFTagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.lf_tag_pair

LFTagsList: TypeAlias = list["capo_lakeformation.types.lf_tag_pair.LFTagPair"]


# --- restJson1 ser/de ---
def _serialize_json(value: LFTagsList) -> list:
    import capo_lakeformation.types.lf_tag_pair

    out: list = []
    for item in value:
        out.append(capo_lakeformation.types.lf_tag_pair._serialize_json(item))
    return out


def _deserialize_json(data: list) -> LFTagsList:
    import capo_lakeformation.types.lf_tag_pair

    out: LFTagsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.lf_tag_pair._deserialize_json(item))
    return out
