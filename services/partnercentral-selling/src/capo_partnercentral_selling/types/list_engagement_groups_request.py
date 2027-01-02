"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListEngagementGroupsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.engagement_group_identifiers
    import capo_partnercentral_selling.types.engagement_group_sort
    import capo_partnercentral_selling.types.leads_next_token
    import capo_partnercentral_selling.types.page_size
    import capo_partnercentral_selling.types.readiness_level


class ListEngagementGroupsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog in which to list engagement groups. The following values are valid:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    readiness_level: NotRequired[
        "capo_partnercentral_selling.types.readiness_level.ReadinessLevel"
    ]
    """<p>Filters the results to engagement groups with the specified readiness level. If you omit this field, the operation returns groups of all readiness levels.</p>"""
    sort: NotRequired[
        "capo_partnercentral_selling.types.engagement_group_sort.EngagementGroupSort"
    ]
    """<p>Specifies the field and direction used to sort the results. You can sort by <code>Count</code> or <code>UpdatedAt</code>. If you omit this field, the operation returns groups in recommended order.</p>"""
    engagement_group_identifiers: NotRequired[
        "capo_partnercentral_selling.types.engagement_group_identifiers.EngagementGroupIdentifiers"
    ]
    """<p>Filters the results to the specified engagement groups. Each entry can be an engagement group identifier or an engagement group ARN. You can specify 1 to 10 entries. Identifiers that don't match an active group available to you are ignored.</p>"""
    max_results: NotRequired["capo_partnercentral_selling.types.page_size.PageSize"]
    """<p>Specifies the maximum number of results to return in a single call. If you omit this value, the operation returns up to 20 results. Use this value to control pagination together with <code>NextToken</code>.</p>"""
    next_token: NotRequired[
        "capo_partnercentral_selling.types.leads_next_token.LeadsNextToken"
    ]
    """<p>A pagination token returned by a previous call. Pass it in a subsequent call to retrieve the next page of results. Omit it on the first call.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListEngagementGroupsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "readiness_level" in value:
        import capo_partnercentral_selling.types.readiness_level

        out["ReadinessLevel"] = (
            capo_partnercentral_selling.types.readiness_level._serialize_aws_json_1_0(
                value["readiness_level"]
            )
        )
    if "sort" in value:
        import capo_partnercentral_selling.types.engagement_group_sort

        out["Sort"] = (
            capo_partnercentral_selling.types.engagement_group_sort._serialize_aws_json_1_0(
                value["sort"]
            )
        )
    if "engagement_group_identifiers" in value:
        import capo_partnercentral_selling.types.engagement_group_identifiers

        out["EngagementGroupIdentifiers"] = (
            capo_partnercentral_selling.types.engagement_group_identifiers._serialize_aws_json_1_0(
                value["engagement_group_identifiers"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
