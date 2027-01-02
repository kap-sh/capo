"""Generated from Smithy shape ``com.amazonaws.organizations#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.tag

Tags: TypeAlias = list["capo_organizations.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Tags) -> list:
    import capo_organizations.types.tag

    out: list = []
    for item in value:
        out.append(capo_organizations.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Tags:
    import capo_organizations.types.tag

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_organizations.types.tag._deserialize_aws_json_1_1(item))
    return out
