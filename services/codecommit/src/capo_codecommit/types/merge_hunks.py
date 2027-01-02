"""Generated from Smithy shape ``com.amazonaws.codecommit#MergeHunks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.merge_hunk

MergeHunks: TypeAlias = list["capo_codecommit.types.merge_hunk.MergeHunk"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MergeHunks:
    import capo_codecommit.types.merge_hunk

    out: MergeHunks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.merge_hunk._deserialize_aws_json_1_1(item))
    return out
