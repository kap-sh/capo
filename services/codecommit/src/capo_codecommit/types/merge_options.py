"""Generated from Smithy shape ``com.amazonaws.codecommit#MergeOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.merge_option_type_enum

MergeOptions: TypeAlias = list[
    "capo_codecommit.types.merge_option_type_enum.MergeOptionTypeEnum"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MergeOptions:
    import capo_codecommit.types.merge_option_type_enum

    out: MergeOptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.merge_option_type_enum._deserialize_aws_json_1_1(item)
        )
    return out
