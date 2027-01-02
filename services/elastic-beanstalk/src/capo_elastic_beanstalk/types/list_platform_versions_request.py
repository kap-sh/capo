"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ListPlatformVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.platform_filters
    import capo_elastic_beanstalk.types.platform_max_records
    import capo_elastic_beanstalk.types.token


class ListPlatformVersionsRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_elastic_beanstalk.types.platform_filters.PlatformFilters"
    ]
    """<p>Criteria for restricting the resulting list of platform versions. The filter is interpreted as a logical conjunction (AND) of the separate <code>PlatformFilter</code> terms.</p>"""
    max_records: NotRequired[
        "capo_elastic_beanstalk.types.platform_max_records.PlatformMaxRecords"
    ]
    """<p>The maximum number of platform version values returned in one call.</p>"""
    next_token: NotRequired["capo_elastic_beanstalk.types.token.Token"]
    """<p>For a paginated request. Specify a token from a previous response page to retrieve the next response page. All other parameter values must be identical to the ones specified in the initial request.</p> <p>If no <code>NextToken</code> is specified, the first page is retrieved.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListPlatformVersionsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "filters" in value:
        import capo_elastic_beanstalk.types.platform_filters

        capo_elastic_beanstalk.types.platform_filters._serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
