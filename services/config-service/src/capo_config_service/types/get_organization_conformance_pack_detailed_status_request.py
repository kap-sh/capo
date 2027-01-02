"""Generated from Smithy shape ``com.amazonaws.configservice#GetOrganizationConformancePackDetailedStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.cosmos_page_limit
    import capo_config_service.types.organization_conformance_pack_name
    import capo_config_service.types.organization_resource_detailed_status_filters
    import capo_config_service.types.string


class GetOrganizationConformancePackDetailedStatusRequest(TypedDict, closed=True):
    organization_conformance_pack_name: "capo_config_service.types.organization_conformance_pack_name.OrganizationConformancePackName"
    """<p>The name of organization conformance pack for which you want status details for member accounts.</p>"""
    filters: NotRequired[
        "capo_config_service.types.organization_resource_detailed_status_filters.OrganizationResourceDetailedStatusFilters"
    ]
    """<p>An <code>OrganizationResourceDetailedStatusFilters</code> object.</p>"""
    limit: NotRequired["capo_config_service.types.cosmos_page_limit.CosmosPageLimit"]
    """<p>The maximum number of <code>OrganizationConformancePackDetailedStatuses</code> returned on each page. If you do not specify a number, Config uses the default. The default is 100. </p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: GetOrganizationConformancePackDetailedStatusRequest,
) -> dict:
    out: dict = {}
    out["OrganizationConformancePackName"] = value["organization_conformance_pack_name"]
    if "filters" in value:
        import capo_config_service.types.organization_resource_detailed_status_filters

        out["Filters"] = (
            capo_config_service.types.organization_resource_detailed_status_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
