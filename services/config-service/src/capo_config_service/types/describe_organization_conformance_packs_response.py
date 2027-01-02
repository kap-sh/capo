"""Generated from Smithy shape ``com.amazonaws.configservice#DescribeOrganizationConformancePacksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.organization_conformance_packs
    import capo_config_service.types.string


class DescribeOrganizationConformancePacksResponse(TypedDict, closed=True):
    organization_conformance_packs: NotRequired[
        "capo_config_service.types.organization_conformance_packs.OrganizationConformancePacks"
    ]
    """<p>Returns a list of OrganizationConformancePacks objects.</p>"""
    next_token: NotRequired["capo_config_service.types.string.String"]
    """<p>The nextToken string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeOrganizationConformancePacksResponse:
    out: DescribeOrganizationConformancePacksResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationConformancePacks") is not None:
        import capo_config_service.types.organization_conformance_packs

        out["organization_conformance_packs"] = (
            capo_config_service.types.organization_conformance_packs._deserialize_aws_json_1_1(
                data["OrganizationConformancePacks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
