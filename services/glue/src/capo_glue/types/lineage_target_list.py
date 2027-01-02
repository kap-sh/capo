"""Generated from Smithy shape ``com.amazonaws.glue#LineageTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.lineage_target

LineageTargetList: TypeAlias = list["capo_glue.types.lineage_target.LineageTarget"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LineageTargetList) -> list:
    import capo_glue.types.lineage_target

    out: list = []
    for item in value:
        out.append(capo_glue.types.lineage_target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> LineageTargetList:
    import capo_glue.types.lineage_target

    out: LineageTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.lineage_target._deserialize_aws_json_1_1(item))
    return out
