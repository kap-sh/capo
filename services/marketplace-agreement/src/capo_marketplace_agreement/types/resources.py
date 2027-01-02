"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#Resources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.resource

Resources: TypeAlias = list["capo_marketplace_agreement.types.resource.Resource"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Resources:
    import capo_marketplace_agreement.types.resource

    out: Resources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.resource._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Resources:
    import capo_marketplace_agreement.types.resource

    out: Resources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_agreement.types.resource._deserialize_cbor(item))
    return out
