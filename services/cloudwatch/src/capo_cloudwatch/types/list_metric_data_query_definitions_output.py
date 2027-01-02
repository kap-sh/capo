"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ListMetricDataQueryDefinitionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.metric_data_query_definition_next_token
    import capo_cloudwatch.types.metric_data_query_definition_summaries


class ListMetricDataQueryDefinitionsOutput(TypedDict, closed=True):
    items: NotRequired[
        "capo_cloudwatch.types.metric_data_query_definition_summaries.MetricDataQueryDefinitionSummaries"
    ]
    """<p>A list of metric data query definition summaries.</p>"""
    next_token: NotRequired[
        "capo_cloudwatch.types.metric_data_query_definition_next_token.MetricDataQueryDefinitionNextToken"
    ]
    """<p>The token to use when requesting the next set of results. If this field is absent, there are no more results to retrieve.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListMetricDataQueryDefinitionsOutput:
    out: ListMetricDataQueryDefinitionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_cloudwatch.types.metric_data_query_definition_summaries

        out["items"] = (
            capo_cloudwatch.types.metric_data_query_definition_summaries._deserialize_aws_json_1_0(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListMetricDataQueryDefinitionsOutput:
    out: ListMetricDataQueryDefinitionsOutput = {}  # type: ignore[typeddict-item]
    child_items = el.find("Items")
    if child_items is not None:
        import capo_cloudwatch.types.metric_data_query_definition_summaries

        out["items"] = (
            capo_cloudwatch.types.metric_data_query_definition_summaries._deserialize_query(
                child_items
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListMetricDataQueryDefinitionsOutput:
    out: ListMetricDataQueryDefinitionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_cloudwatch.types.metric_data_query_definition_summaries

        out["items"] = (
            capo_cloudwatch.types.metric_data_query_definition_summaries._deserialize_cbor(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
