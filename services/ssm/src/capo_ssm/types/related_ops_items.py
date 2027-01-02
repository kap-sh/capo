"""Generated from Smithy shape ``com.amazonaws.ssm#RelatedOpsItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.related_ops_item

RelatedOpsItems: TypeAlias = list["capo_ssm.types.related_ops_item.RelatedOpsItem"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RelatedOpsItems) -> list:
    import capo_ssm.types.related_ops_item

    out: list = []
    for item in value:
        out.append(capo_ssm.types.related_ops_item._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> RelatedOpsItems:
    import capo_ssm.types.related_ops_item

    out: RelatedOpsItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.related_ops_item._deserialize_aws_json_1_1(item))
    return out
