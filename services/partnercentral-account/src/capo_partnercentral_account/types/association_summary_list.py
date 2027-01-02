"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#AssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.association_summary

AssociationSummaryList: TypeAlias = list[
    "capo_partnercentral_account.types.association_summary.AssociationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AssociationSummaryList:
    import capo_partnercentral_account.types.association_summary

    out: AssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.association_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
