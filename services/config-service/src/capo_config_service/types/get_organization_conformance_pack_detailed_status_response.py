"""Generated from Smithy shape ``com.amazonaws.configservice#GetOrganizationConformancePackDetailedStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.organization_conformance_pack_detailed_statuses
    import capo_config_service.types.string


class GetOrganizationConformancePackDetailedStatusResponse(TypedDict, closed=True):
    organization_conformance_pack_detailed_statuses: NotRequired[
        "capo_config_service.types.organization_conformance_pack_detailed_statuses.OrganizationConformancePackDetailedStatuses"
    ]
    """<p>A list of <code>OrganizationConformancePackDetailedStatus</code> objects. </p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The nextToken string returned on a previous page that you use to get the next page of results in a paginated response. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> GetOrganizationConformancePackDetailedStatusResponse:
    out: GetOrganizationConformancePackDetailedStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationConformancePackDetailedStatuses") is not None:
        import capo_config_service.types.organization_conformance_pack_detailed_statuses

        out["organization_conformance_pack_detailed_statuses"] = (
            capo_config_service.types.organization_conformance_pack_detailed_statuses._deserialize_aws_json_1_1(
                data["OrganizationConformancePackDetailedStatuses"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
