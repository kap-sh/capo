"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#ActivationIssueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.activation_issue

ActivationIssueList: TypeAlias = list[
    "capo_partnercentral_marketing.types.activation_issue.ActivationIssue"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ActivationIssueList:
    import capo_partnercentral_marketing.types.activation_issue

    out: ActivationIssueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_marketing.types.activation_issue._deserialize_cbor(item)
        )
    return out
