"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BuyerApprovers``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.approver

BuyerApprovers: TypeAlias = list["capo_marketplace_agreement.types.approver.Approver"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BuyerApprovers:
    import capo_marketplace_agreement.types.approver

    out: BuyerApprovers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.approver._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BuyerApprovers:
    import capo_marketplace_agreement.types.approver

    out: BuyerApprovers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_agreement.types.approver._deserialize_cbor(item))
    return out


def _redact_sensitive(value: BuyerApprovers) -> list[Any]:
    import capo_marketplace_agreement.types.approver

    return [
        capo_marketplace_agreement.types.approver._redact_sensitive(item)
        for item in value
    ]
