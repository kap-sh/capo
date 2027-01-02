"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#PrimaryNeedsFromAws``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.primary_need_from_aws

PrimaryNeedsFromAws: TypeAlias = list[
    "capo_partnercentral_selling.types.primary_need_from_aws.PrimaryNeedFromAws"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PrimaryNeedsFromAws) -> list:
    import capo_partnercentral_selling.types.primary_need_from_aws

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.primary_need_from_aws._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> PrimaryNeedsFromAws:
    import capo_partnercentral_selling.types.primary_need_from_aws

    out: PrimaryNeedsFromAws = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.primary_need_from_aws._deserialize_aws_json_1_0(
                item
            )
        )
    return out
