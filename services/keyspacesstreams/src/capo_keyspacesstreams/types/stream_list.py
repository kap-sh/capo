"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#StreamList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.stream

StreamList: TypeAlias = list["capo_keyspacesstreams.types.stream.Stream"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> StreamList:
    import capo_keyspacesstreams.types.stream

    out: StreamList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_keyspacesstreams.types.stream._deserialize_aws_json_1_0(item))
    return out
