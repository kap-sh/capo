"""Generated from Smithy shape ``com.amazonaws.cloudtrail#Templates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.template

Templates: TypeAlias = list["capo_cloudtrail.types.template.Template"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Templates) -> list:
    import capo_cloudtrail.types.template

    out: list = []
    for item in value:
        out.append(capo_cloudtrail.types.template._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Templates:
    import capo_cloudtrail.types.template

    out: Templates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.template._deserialize_aws_json_1_1(item))
    return out
