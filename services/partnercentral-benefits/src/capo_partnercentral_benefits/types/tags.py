"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.tag

Tags: TypeAlias = list["capo_partnercentral_benefits.types.tag.Tag"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Tags) -> list:
    import capo_partnercentral_benefits.types.tag

    out: list = []
    for item in value:
        out.append(capo_partnercentral_benefits.types.tag._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> Tags:
    import capo_partnercentral_benefits.types.tag

    out: Tags = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_benefits.types.tag._deserialize_aws_json_1_0(item)
        )
    return out
