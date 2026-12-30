"""Generated from Smithy shape ``com.amazonaws.artifact#CustomerAgreementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_artifact.types.customer_agreement_summary

CustomerAgreementList: TypeAlias = list[
    "capo_artifact.types.customer_agreement_summary.CustomerAgreementSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CustomerAgreementList:
    import capo_artifact.types.customer_agreement_summary

    out: CustomerAgreementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_artifact.types.customer_agreement_summary.deserialize_json(item)
        )
    return out
