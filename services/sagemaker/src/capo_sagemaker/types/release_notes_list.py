"""Generated from Smithy shape ``com.amazonaws.sagemaker#ReleaseNotesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.string1024

ReleaseNotesList: TypeAlias = list["capo_sagemaker.types.string1024.String1024"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ReleaseNotesList:
    return [item for item in data if item is not None]
