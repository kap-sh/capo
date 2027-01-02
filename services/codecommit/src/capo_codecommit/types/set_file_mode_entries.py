"""Generated from Smithy shape ``com.amazonaws.codecommit#SetFileModeEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.set_file_mode_entry

SetFileModeEntries: TypeAlias = list[
    "capo_codecommit.types.set_file_mode_entry.SetFileModeEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SetFileModeEntries) -> list:
    import capo_codecommit.types.set_file_mode_entry

    out: list = []
    for item in value:
        out.append(
            capo_codecommit.types.set_file_mode_entry._serialize_aws_json_1_1(item)
        )
    return out
