"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#AttachmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.attachment_summary

AttachmentSummaryList: TypeAlias = list[
    "capo_partnercentral_account.types.attachment_summary.AttachmentSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AttachmentSummaryList:
    import capo_partnercentral_account.types.attachment_summary

    out: AttachmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.attachment_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
