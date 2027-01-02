"""Generated from Smithy shape ``com.amazonaws.servicecatalog#PortfolioDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.portfolio_detail

PortfolioDetails: TypeAlias = list[
    "capo_service_catalog.types.portfolio_detail.PortfolioDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PortfolioDetails:
    import capo_service_catalog.types.portfolio_detail

    out: PortfolioDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.portfolio_detail._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PortfolioDetails:
    import capo_service_catalog.types.portfolio_detail

    out: PortfolioDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_service_catalog.types.portfolio_detail._deserialize_cbor(item))
    return out
