"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#RecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.record

RecordList: TypeAlias = list["capo_keyspacesstreams.types.record.Record"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RecordList:
    import capo_keyspacesstreams.types.record

    out: RecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_keyspacesstreams.types.record._deserialize_aws_json_1_0(item))
    return out
