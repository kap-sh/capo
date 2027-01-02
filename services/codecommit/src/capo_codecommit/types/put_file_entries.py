"""Generated from Smithy shape ``com.amazonaws.codecommit#PutFileEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.put_file_entry

PutFileEntries: TypeAlias = list["capo_codecommit.types.put_file_entry.PutFileEntry"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutFileEntries) -> list:
    import capo_codecommit.types.put_file_entry

    out: list = []
    for item in value:
        out.append(capo_codecommit.types.put_file_entry._serialize_aws_json_1_1(item))
    return out
