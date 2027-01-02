"""Generated from Smithy shape ``com.amazonaws.mturk#ParameterMapEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.parameter_map_entry

ParameterMapEntryList: TypeAlias = list[
    "capo_mturk.types.parameter_map_entry.ParameterMapEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParameterMapEntryList) -> list:
    import capo_mturk.types.parameter_map_entry

    out: list = []
    for item in value:
        out.append(capo_mturk.types.parameter_map_entry._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ParameterMapEntryList:
    import capo_mturk.types.parameter_map_entry

    out: ParameterMapEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mturk.types.parameter_map_entry._deserialize_aws_json_1_1(item))
    return out
