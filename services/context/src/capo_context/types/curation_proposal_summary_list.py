"""Generated from Smithy shape ``com.amazonaws.context#CurationProposalSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.curation_proposal_summary

CurationProposalSummaryList: TypeAlias = list[
    "capo_context.types.curation_proposal_summary.CurationProposalSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CurationProposalSummaryList) -> list:
    import capo_context.types.curation_proposal_summary

    out: list = []
    for item in value:
        out.append(capo_context.types.curation_proposal_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CurationProposalSummaryList:
    import capo_context.types.curation_proposal_summary

    out: CurationProposalSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.curation_proposal_summary.deserialize_cbor(item))
    return out
