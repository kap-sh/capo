"""Generated from Smithy shape ``com.amazonaws.acm#AcmeExternalAccountBindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.acme_external_account_binding_summary

AcmeExternalAccountBindingList: TypeAlias = list[
    "capo_acm.types.acme_external_account_binding_summary.AcmeExternalAccountBindingSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AcmeExternalAccountBindingList:
    import capo_acm.types.acme_external_account_binding_summary

    out: AcmeExternalAccountBindingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm.types.acme_external_account_binding_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
