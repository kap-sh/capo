"""Generated from Smithy shape ``com.amazonaws.wafv2#DataPointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.data_point_entry

DataPointsList: TypeAlias = list["capo_wafv2.types.data_point_entry.DataPointEntry"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataPointsList:
    import capo_wafv2.types.data_point_entry

    out: DataPointsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.data_point_entry._deserialize_aws_json_1_1(item))
    return out
