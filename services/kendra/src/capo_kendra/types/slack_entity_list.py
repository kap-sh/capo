"""Generated from Smithy shape ``com.amazonaws.kendra#SlackEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.slack_entity

SlackEntityList: TypeAlias = list["capo_kendra.types.slack_entity.SlackEntity"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SlackEntityList) -> list:
    import capo_kendra.types.slack_entity

    out: list = []
    for item in value:
        out.append(capo_kendra.types.slack_entity._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> SlackEntityList:
    import capo_kendra.types.slack_entity

    out: SlackEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.slack_entity._deserialize_aws_json_1_1(item))
    return out
