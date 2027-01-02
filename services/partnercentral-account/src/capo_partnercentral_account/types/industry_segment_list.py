"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#IndustrySegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.industry_segment

IndustrySegmentList: TypeAlias = list[
    "capo_partnercentral_account.types.industry_segment.IndustrySegment"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IndustrySegmentList) -> list:
    import capo_partnercentral_account.types.industry_segment

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_account.types.industry_segment._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> IndustrySegmentList:
    import capo_partnercentral_account.types.industry_segment

    out: IndustrySegmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.industry_segment._deserialize_aws_json_1_0(
                item
            )
        )
    return out
