"""Generated from Smithy shape ``com.amazonaws.iotsecuretunneling#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsecuretunneling.types.tag

TagList: TypeAlias = list["capo_iotsecuretunneling.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagList) -> list:
    import capo_iotsecuretunneling.types.tag

    out: list = []
    for item in value:
        out.append(capo_iotsecuretunneling.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> TagList:
    import capo_iotsecuretunneling.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsecuretunneling.types.tag._deserialize_aws_json_1_1(item))
    return out
