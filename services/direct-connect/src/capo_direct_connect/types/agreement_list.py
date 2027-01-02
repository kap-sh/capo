"""Generated from Smithy shape ``com.amazonaws.directconnect#AgreementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.customer_agreement

AgreementList: TypeAlias = list[
    "capo_direct_connect.types.customer_agreement.CustomerAgreement"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgreementList:
    import capo_direct_connect.types.customer_agreement

    out: AgreementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.customer_agreement._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgreementList:
    import capo_direct_connect.types.customer_agreement

    out: AgreementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_direct_connect.types.customer_agreement._deserialize_cbor(item))
    return out
