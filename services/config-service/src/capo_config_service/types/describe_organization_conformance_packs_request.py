"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeOrganizationConformancePacksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.cosmos_page_limit
    import capo_config_service.types.organization_conformance_pack_names
    import capo_config_service.types.string


class DescribeOrganizationConformancePacksRequest(TypedDict, closed=True):
    organization_conformance_pack_names: NotRequired[
        "capo_config_service.types.organization_conformance_pack_names.OrganizationConformancePackNames"
    ]
    """<p>The name that you assign to an organization conformance pack.</p>"""
    limit: NotRequired["capo_config_service.types.cosmos_page_limit.CosmosPageLimit"]
    """<p>The maximum number of organization config packs returned on each page. If you do no specify a number, Config uses the default. The default is 100.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The nextToken string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeOrganizationConformancePacksRequest) -> dict:
    out: dict = {}
    if "organization_conformance_pack_names" in value:
        import capo_config_service.types.organization_conformance_pack_names

        out["OrganizationConformancePackNames"] = (
            capo_config_service.types.organization_conformance_pack_names._serialize_aws_json_1_1(
                value["organization_conformance_pack_names"]
            )
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
