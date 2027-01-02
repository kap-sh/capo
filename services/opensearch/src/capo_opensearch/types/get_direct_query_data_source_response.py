"""Generated from Smithy shape ``com.amazonaws.opensearch#GetDirectQueryDataSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.direct_query_data_source_description
    import capo_opensearch.types.direct_query_data_source_name
    import capo_opensearch.types.direct_query_data_source_type
    import capo_opensearch.types.direct_query_open_search_arn_list
    import capo_opensearch.types.policy_document
    import capo_opensearch.types.string


class GetDirectQueryDataSourceResponse(TypedDict, closed=True):
    data_source_name: NotRequired[
        "capo_opensearch.types.direct_query_data_source_name.DirectQueryDataSourceName"
    ]
    """<p> A unique, user-defined label to identify the data source within your OpenSearch Service environment. </p>"""
    data_source_type: NotRequired[
        "capo_opensearch.types.direct_query_data_source_type.DirectQueryDataSourceType"
    ]
    """<p> The supported Amazon Web Services service that is used as the source for direct queries in OpenSearch Service. </p>"""
    description: NotRequired[
        "capo_opensearch.types.direct_query_data_source_description.DirectQueryDataSourceDescription"
    ]
    """<p> A description that provides additional context and details about the data source. </p>"""
    open_search_arns: NotRequired[
        "capo_opensearch.types.direct_query_open_search_arn_list.DirectQueryOpenSearchARNList"
    ]
    """<p> A list of Amazon Resource Names (ARNs) for the OpenSearch collections that are associated with the direct query data source. </p>"""
    data_source_access_policy: NotRequired[
        "capo_opensearch.types.policy_document.PolicyDocument"
    ]
    """<p> The IAM access policy document that defines the permissions for accessing the direct query data source. Returns the current policy configuration in JSON format, or null if no custom policy is configured. </p>"""
    data_source_arn: NotRequired["capo_opensearch.types.string.String"]
    """<p> The unique, system-generated identifier that represents the data source. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDirectQueryDataSourceResponse:
    out: GetDirectQueryDataSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataSourceName") is not None:
        out["data_source_name"] = data["DataSourceName"]
    if data.get("DataSourceType") is not None:
        import capo_opensearch.types.direct_query_data_source_type

        out["data_source_type"] = (
            capo_opensearch.types.direct_query_data_source_type._deserialize_json(
                data["DataSourceType"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("OpenSearchArns") is not None:
        import capo_opensearch.types.direct_query_open_search_arn_list

        out["open_search_arns"] = (
            capo_opensearch.types.direct_query_open_search_arn_list._deserialize_json(
                data["OpenSearchArns"]
            )
        )
    if data.get("DataSourceAccessPolicy") is not None:
        out["data_source_access_policy"] = data["DataSourceAccessPolicy"]
    if data.get("DataSourceArn") is not None:
        out["data_source_arn"] = data["DataSourceArn"]
    return out
