"""Generated from Smithy shape ``com.amazonaws.inspector#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.tag

Tags: TypeAlias = list["capo_inspector.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Tags:
    import capo_inspector.types.tag

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector.types.tag._deserialize_aws_json_1_1(item))
    return out
