"""Generated from Smithy shape ``com.amazonaws.codecommit#RevisionDag``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.file_version

RevisionDag: TypeAlias = list["capo_codecommit.types.file_version.FileVersion"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RevisionDag:
    import capo_codecommit.types.file_version

    out: RevisionDag = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.file_version._deserialize_aws_json_1_1(item))
    return out
