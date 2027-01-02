"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeIntegrationsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.describe_integrations_filter_list
    import capo_redshift.types.integer_optional
    import capo_redshift.types.integration_arn
    import capo_redshift.types.string


class DescribeIntegrationsMessage(TypedDict, closed=True):
    integration_arn: NotRequired["capo_redshift.types.integration_arn.IntegrationArn"]
    """<p>The unique identifier of the integration.</p>"""
    max_records: NotRequired["capo_redshift.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified <code>MaxRecords</code> value, a value is returned in a <code>marker</code> field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. </p> <p>Default: <code>100</code> </p> <p>Constraints: minimum 20, maximum 100.</p>"""
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>An optional pagination token provided by a previous <code>DescribeIntegrations</code> request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    filters: NotRequired[
        "capo_redshift.types.describe_integrations_filter_list.DescribeIntegrationsFilterList"
    ]
    """<p>A filter that specifies one or more resources to return.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeIntegrationsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "integration_arn" in value:
        pairs.append((f"{key_prefix}IntegrationArn", str(value["integration_arn"])))
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "filters" in value:
        import capo_redshift.types.describe_integrations_filter_list

        capo_redshift.types.describe_integrations_filter_list._serialize_query(
            value["filters"], pairs, f"{key_prefix}Filters"
        )
