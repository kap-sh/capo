"""Generated from Smithy shape ``com.amazonaws.cloudwatch#MetricDataQueryDefinitionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.metric_data_query_definition_summary

MetricDataQueryDefinitionSummaries: TypeAlias = list[
    "capo_cloudwatch.types.metric_data_query_definition_summary.MetricDataQueryDefinitionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> MetricDataQueryDefinitionSummaries:
    import capo_cloudwatch.types.metric_data_query_definition_summary

    out: MetricDataQueryDefinitionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch.types.metric_data_query_definition_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MetricDataQueryDefinitionSummaries:
    import capo_cloudwatch.types.metric_data_query_definition_summary

    out: MetricDataQueryDefinitionSummaries = []
    for child in el.findall("member"):
        out.append(
            capo_cloudwatch.types.metric_data_query_definition_summary._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> MetricDataQueryDefinitionSummaries:
    import capo_cloudwatch.types.metric_data_query_definition_summary

    out: MetricDataQueryDefinitionSummaries = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudwatch.types.metric_data_query_definition_summary._deserialize_query(
                child
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MetricDataQueryDefinitionSummaries:
    import capo_cloudwatch.types.metric_data_query_definition_summary

    out: MetricDataQueryDefinitionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch.types.metric_data_query_definition_summary._deserialize_cbor(
                item
            )
        )
    return out
