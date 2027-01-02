"""Generated from Smithy shape ``com.amazonaws.sagemaker#PartnerAppSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.partner_app_summary

PartnerAppSummaries: TypeAlias = list[
    "capo_sagemaker.types.partner_app_summary.PartnerAppSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PartnerAppSummaries:
    import capo_sagemaker.types.partner_app_summary

    out: PartnerAppSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.partner_app_summary._deserialize_aws_json_1_1(item)
        )
    return out
