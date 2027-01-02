"""Generated from Smithy shape ``com.amazonaws.glue#FilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.filter_value

FilterValues: TypeAlias = list["capo_glue.types.filter_value.FilterValue"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterValues) -> list:
    import capo_glue.types.filter_value

    out: list = []
    for item in value:
        out.append(capo_glue.types.filter_value._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> FilterValues:
    import capo_glue.types.filter_value

    out: FilterValues = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.filter_value._deserialize_aws_json_1_1(item))
    return out
