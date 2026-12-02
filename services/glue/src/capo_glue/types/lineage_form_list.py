"""Generated from Smithy shape ``com.amazonaws.glue#LineageFormList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.lineage_form

LineageFormList: TypeAlias = list["capo_glue.types.lineage_form.LineageForm"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LineageFormList) -> list:
    import capo_glue.types.lineage_form

    out: list = []
    for item in value:
        out.append(capo_glue.types.lineage_form.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> LineageFormList:
    import capo_glue.types.lineage_form

    out: LineageFormList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.lineage_form.deserialize_aws_json_1_1(item))
    return out
