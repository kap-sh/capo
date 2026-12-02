"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DomainAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.domain_association_summary

DomainAssociationSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.domain_association_summary.DomainAssociationSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: DomainAssociationSummaryList) -> list:
    import capo_amplifygen3.types.domain_association_summary

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.domain_association_summary.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> DomainAssociationSummaryList:
    import capo_amplifygen3.types.domain_association_summary

    out: DomainAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.domain_association_summary.deserialize_json(item)
        )
    return out
