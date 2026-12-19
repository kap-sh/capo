"""Generated from Smithy shape ``com.amazonaws.coda#StringFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.string_filter

StringFilterList: TypeAlias = list["capo_coda.types.string_filter.StringFilter"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: StringFilterList) -> list:
    import capo_coda.types.string_filter

    out: list = []
    for item in value:
        out.append(capo_coda.types.string_filter.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> StringFilterList:
    import capo_coda.types.string_filter

    out: StringFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.string_filter.deserialize_aws_json_1_0(item))
    return out
