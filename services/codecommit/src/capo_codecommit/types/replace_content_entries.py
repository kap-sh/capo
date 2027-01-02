"""Generated from Smithy shape ``com.amazonaws.codecommit#ReplaceContentEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.replace_content_entry

ReplaceContentEntries: TypeAlias = list[
    "capo_codecommit.types.replace_content_entry.ReplaceContentEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReplaceContentEntries) -> list:
    import capo_codecommit.types.replace_content_entry

    out: list = []
    for item in value:
        out.append(
            capo_codecommit.types.replace_content_entry._serialize_aws_json_1_1(item)
        )
    return out
