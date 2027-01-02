"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AgreementRequestTermList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_request_term

AgreementRequestTermList: TypeAlias = list[
    "capo_marketplace_agreement.types.agreement_request_term.AgreementRequestTerm"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AgreementRequestTermList:
    import capo_marketplace_agreement.types.agreement_request_term

    out: AgreementRequestTermList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.agreement_request_term._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgreementRequestTermList:
    import capo_marketplace_agreement.types.agreement_request_term

    out: AgreementRequestTermList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.agreement_request_term._deserialize_cbor(
                item
            )
        )
    return out
