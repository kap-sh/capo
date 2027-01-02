"""Generated from Smithy shape ``com.amazonaws.b2bi#PartnershipList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_b2bi.types.partnership_summary

PartnershipList: TypeAlias = list[
    "capo_b2bi.types.partnership_summary.PartnershipSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PartnershipList:
    import capo_b2bi.types.partnership_summary

    out: PartnershipList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_b2bi.types.partnership_summary._deserialize_aws_json_1_0(item))
    return out
