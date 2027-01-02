"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ArchiveResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.archive

ArchiveResponseList: TypeAlias = list["capo_cloudwatch_events.types.archive.Archive"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ArchiveResponseList:
    import capo_cloudwatch_events.types.archive

    out: ArchiveResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch_events.types.archive._deserialize_aws_json_1_1(item))
    return out
