"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DomainAssociationAccountSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.domain_association_account_summary

DomainAssociationAccountSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.domain_association_account_summary.DomainAssociationAccountSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainAssociationAccountSummaryList:
    import capo_amplifygen3.types.domain_association_account_summary

    out: DomainAssociationAccountSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.domain_association_account_summary._deserialize_json(
                item
            )
        )
    return out
