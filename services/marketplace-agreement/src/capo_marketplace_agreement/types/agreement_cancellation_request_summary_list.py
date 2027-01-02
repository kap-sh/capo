"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AgreementCancellationRequestSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_cancellation_request_summary

AgreementCancellationRequestSummaryList: TypeAlias = list[
    "capo_marketplace_agreement.types.agreement_cancellation_request_summary.AgreementCancellationRequestSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AgreementCancellationRequestSummaryList:
    import capo_marketplace_agreement.types.agreement_cancellation_request_summary

    out: AgreementCancellationRequestSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.agreement_cancellation_request_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgreementCancellationRequestSummaryList:
    import capo_marketplace_agreement.types.agreement_cancellation_request_summary

    out: AgreementCancellationRequestSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.agreement_cancellation_request_summary._deserialize_cbor(
                item
            )
        )
    return out
