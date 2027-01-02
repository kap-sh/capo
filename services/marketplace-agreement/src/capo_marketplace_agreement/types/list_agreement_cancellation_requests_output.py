"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ListAgreementCancellationRequestsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_cancellation_request_summary_list
    import capo_marketplace_agreement.types.next_token


class ListAgreementCancellationRequestsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_marketplace_agreement.types.next_token.NextToken"]
    """<p>The token used for pagination. The field is <code>null</code> if there are no more results.</p>"""
    items: NotRequired[
        "capo_marketplace_agreement.types.agreement_cancellation_request_summary_list.AgreementCancellationRequestSummaryList"
    ]
    """<p>An array of <code>AgreementCancellationRequestSummary</code> objects containing summary information about each cancellation request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListAgreementCancellationRequestsOutput:
    out: ListAgreementCancellationRequestsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_marketplace_agreement.types.agreement_cancellation_request_summary_list

        out["items"] = (
            capo_marketplace_agreement.types.agreement_cancellation_request_summary_list._deserialize_aws_json_1_0(
                data["items"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAgreementCancellationRequestsOutput:
    out: ListAgreementCancellationRequestsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_marketplace_agreement.types.agreement_cancellation_request_summary_list

        out["items"] = (
            capo_marketplace_agreement.types.agreement_cancellation_request_summary_list._deserialize_cbor(
                data["items"]
            )
        )
    return out
