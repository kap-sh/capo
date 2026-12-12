"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#AssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.association_summary

AssociationSummaryList: TypeAlias = list[
    "capo_partnercentral_account.types.association_summary.AssociationSummary"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AssociationSummaryList) -> list:
    import capo_partnercentral_account.types.association_summary

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_account.types.association_summary.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> AssociationSummaryList:
    import capo_partnercentral_account.types.association_summary

    out: AssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.association_summary.deserialize_aws_json_1_0(
                item
            )
        )
    return out
