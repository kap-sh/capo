"""Generated from Smithy shape ``com.amazonaws.codecommit#FilePaths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.path

FilePaths: TypeAlias = list["capo_codecommit.types.path.Path"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilePaths) -> list:
    return list(value)
