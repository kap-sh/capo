"""Generated from Smithy shape ``com.amazonaws.servicecatalog#DescribePortfolioShareStatusOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.id
    import capo_service_catalog.types.organization_node_value
    import capo_service_catalog.types.share_details
    import capo_service_catalog.types.share_status


class DescribePortfolioShareStatusOutput(TypedDict, closed=True):
    portfolio_share_token: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The token for the portfolio share operation. For example, <code>share-6v24abcdefghi</code>.</p>"""
    portfolio_id: NotRequired["capo_service_catalog.types.id.Id"]
    """<p>The portfolio identifier.</p>"""
    organization_node_value: NotRequired[
        "capo_service_catalog.types.organization_node_value.OrganizationNodeValue"
    ]
    """<p>Organization node identifier. It can be either account id, organizational unit id or organization id.</p>"""
    status: NotRequired["capo_service_catalog.types.share_status.ShareStatus"]
    """<p>Status of the portfolio share operation.</p>"""
    share_details: NotRequired["capo_service_catalog.types.share_details.ShareDetails"]
    """<p>Information about the portfolio share operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePortfolioShareStatusOutput:
    out: DescribePortfolioShareStatusOutput = {}  # type: ignore[typeddict-item]
    if data.get("PortfolioShareToken") is not None:
        out["portfolio_share_token"] = data["PortfolioShareToken"]
    if data.get("PortfolioId") is not None:
        out["portfolio_id"] = data["PortfolioId"]
    if data.get("OrganizationNodeValue") is not None:
        out["organization_node_value"] = data["OrganizationNodeValue"]
    if data.get("Status") is not None:
        import capo_service_catalog.types.share_status

        out["status"] = (
            capo_service_catalog.types.share_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("ShareDetails") is not None:
        import capo_service_catalog.types.share_details

        out["share_details"] = (
            capo_service_catalog.types.share_details._deserialize_aws_json_1_1(
                data["ShareDetails"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribePortfolioShareStatusOutput:
    out: DescribePortfolioShareStatusOutput = {}  # type: ignore[typeddict-item]
    if data.get("PortfolioShareToken") is not None:
        out["portfolio_share_token"] = data["PortfolioShareToken"]
    if data.get("PortfolioId") is not None:
        out["portfolio_id"] = data["PortfolioId"]
    if data.get("OrganizationNodeValue") is not None:
        out["organization_node_value"] = data["OrganizationNodeValue"]
    if data.get("Status") is not None:
        import capo_service_catalog.types.share_status

        out["status"] = capo_service_catalog.types.share_status._deserialize_cbor(
            data["Status"]
        )
    if data.get("ShareDetails") is not None:
        import capo_service_catalog.types.share_details

        out["share_details"] = (
            capo_service_catalog.types.share_details._deserialize_cbor(
                data["ShareDetails"]
            )
        )
    return out
