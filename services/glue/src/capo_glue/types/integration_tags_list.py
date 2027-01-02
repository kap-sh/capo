"""Generated from Smithy shape ``com.amazonaws.glue#IntegrationTagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.tag

IntegrationTagsList: TypeAlias = list["capo_glue.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IntegrationTagsList) -> list:
    import capo_glue.types.tag

    out: list = []
    for item in value:
        out.append(capo_glue.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> IntegrationTagsList:
    import capo_glue.types.tag

    out: IntegrationTagsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.tag._deserialize_aws_json_1_1(item))
    return out
