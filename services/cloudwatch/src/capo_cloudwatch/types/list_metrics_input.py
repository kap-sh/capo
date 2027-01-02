"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ListMetricsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.account_id
    import capo_cloudwatch.types.dimension_filters
    import capo_cloudwatch.types.include_linked_accounts
    import capo_cloudwatch.types.metric_name
    import capo_cloudwatch.types.namespace
    import capo_cloudwatch.types.next_token
    import capo_cloudwatch.types.recently_active


class ListMetricsInput(TypedDict, closed=True):
    namespace: NotRequired["capo_cloudwatch.types.namespace.Namespace"]
    """<p>The metric namespace to filter against. Only the namespace that matches exactly will be returned.</p>"""
    metric_name: NotRequired["capo_cloudwatch.types.metric_name.MetricName"]
    """<p>The name of the metric to filter against. Only the metrics with names that match exactly will be returned.</p>"""
    dimensions: NotRequired["capo_cloudwatch.types.dimension_filters.DimensionFilters"]
    """<p>The dimensions to filter against. Only the dimension with names that match exactly will be returned. If you specify one dimension name and a metric has that dimension and also other dimensions, it will be returned.</p>"""
    next_token: NotRequired["capo_cloudwatch.types.next_token.NextToken"]
    """<p>The token returned by a previous call to indicate that there is more data available.</p>"""
    recently_active: NotRequired["capo_cloudwatch.types.recently_active.RecentlyActive"]
    """<p>To filter the results to show only metrics that have had data points published in the past three hours, specify this parameter with a value of <code>PT3H</code>. This is the only valid value for this parameter.</p> <p>The results that are returned are an approximation of the value you specify. There is a low probability that the returned results include metrics with last published data as much as 50 minutes more than the specified time interval.</p> <p>A namespace can contain many metrics that published data in the past two weeks but not in the past three hours. In this case, a page of results can contain few or no metrics and still include a <code>NextToken</code>. You need to continue making calls with the returned <code>NextToken</code> until no token is returned. If you need a continuous feed of active metrics across namespaces, use metric streams. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html">Use metric streams</a>.</p>"""
    include_linked_accounts: NotRequired[
        "capo_cloudwatch.types.include_linked_accounts.IncludeLinkedAccounts"
    ]
    """<p>If you are using this operation in a monitoring account, specify <code>true</code> to include metrics from source accounts in the returned data.</p> <p>The default is <code>false</code>.</p>"""
    owning_account: NotRequired["capo_cloudwatch.types.account_id.AccountId"]
    """<p>When you use this operation in a monitoring account, use this field to return metrics only from one source account. To do so, specify that source account ID in this field, and also specify <code>true</code> for <code>IncludeLinkedAccounts</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListMetricsInput) -> dict:
    out: dict = {}
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "dimensions" in value:
        import capo_cloudwatch.types.dimension_filters

        out["Dimensions"] = (
            capo_cloudwatch.types.dimension_filters._serialize_aws_json_1_0(
                value["dimensions"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "recently_active" in value:
        import capo_cloudwatch.types.recently_active

        out["RecentlyActive"] = (
            capo_cloudwatch.types.recently_active._serialize_aws_json_1_0(
                value["recently_active"]
            )
        )
    if "include_linked_accounts" in value:
        out["IncludeLinkedAccounts"] = value["include_linked_accounts"]
    if "owning_account" in value:
        out["OwningAccount"] = value["owning_account"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListMetricsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "namespace" in value:
        pairs.append((f"{key_prefix}Namespace", str(value["namespace"])))
    if "metric_name" in value:
        pairs.append((f"{key_prefix}MetricName", str(value["metric_name"])))
    if "dimensions" in value:
        import capo_cloudwatch.types.dimension_filters

        capo_cloudwatch.types.dimension_filters._serialize_query(
            value["dimensions"], pairs, f"{key_prefix}Dimensions"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "recently_active" in value:
        import capo_cloudwatch.types.recently_active

        capo_cloudwatch.types.recently_active._serialize_query(
            value["recently_active"], pairs, f"{key_prefix}RecentlyActive"
        )
    if "include_linked_accounts" in value:
        pairs.append(
            (
                f"{key_prefix}IncludeLinkedAccounts",
                "true" if value["include_linked_accounts"] else "false",
            )
        )
    if "owning_account" in value:
        pairs.append((f"{key_prefix}OwningAccount", str(value["owning_account"])))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListMetricsInput) -> dict:
    out: dict = {}
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "dimensions" in value:
        import capo_cloudwatch.types.dimension_filters

        out["Dimensions"] = capo_cloudwatch.types.dimension_filters._serialize_cbor(
            value["dimensions"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "recently_active" in value:
        import capo_cloudwatch.types.recently_active

        out["RecentlyActive"] = capo_cloudwatch.types.recently_active._serialize_cbor(
            value["recently_active"]
        )
    if "include_linked_accounts" in value:
        out["IncludeLinkedAccounts"] = value["include_linked_accounts"]
    if "owning_account" in value:
        out["OwningAccount"] = value["owning_account"]
    return out
