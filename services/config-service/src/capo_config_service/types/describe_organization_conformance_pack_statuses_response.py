"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeOrganizationConformancePackStatusesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.organization_conformance_pack_statuses
    import capo_config_service.types.string


class DescribeOrganizationConformancePackStatusesResponse(TypedDict, closed=True):
    organization_conformance_pack_statuses: NotRequired[
        "capo_config_service.types.organization_conformance_pack_statuses.OrganizationConformancePackStatuses"
    ]
    """<p>A list of <code>OrganizationConformancePackStatus</code> objects. </p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeOrganizationConformancePackStatusesResponse:
    out: DescribeOrganizationConformancePackStatusesResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationConformancePackStatuses") is not None:
        import capo_config_service.types.organization_conformance_pack_statuses

        out["organization_conformance_pack_statuses"] = (
            capo_config_service.types.organization_conformance_pack_statuses._deserialize_aws_json_1_1(
                data["OrganizationConformancePackStatuses"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
