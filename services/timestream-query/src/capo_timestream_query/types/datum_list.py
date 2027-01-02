"""Generated from Smithy shape ``com.amazonaws.timestreamquery#DatumList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_query.types.datum

DatumList: TypeAlias = list["capo_timestream_query.types.datum.Datum"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DatumList:
    import capo_timestream_query.types.datum

    out: DatumList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_timestream_query.types.datum._deserialize_aws_json_1_0(item))
    return out
