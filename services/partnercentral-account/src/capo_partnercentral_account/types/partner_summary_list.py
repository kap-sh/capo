"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#PartnerSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.partner_summary

PartnerSummaryList: TypeAlias = list[
    "capo_partnercentral_account.types.partner_summary.PartnerSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PartnerSummaryList:
    import capo_partnercentral_account.types.partner_summary

    out: PartnerSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.partner_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: PartnerSummaryList) -> list[Any]:
    import capo_partnercentral_account.types.partner_summary

    return [
        capo_partnercentral_account.types.partner_summary._redact_sensitive(item)
        for item in value
    ]
