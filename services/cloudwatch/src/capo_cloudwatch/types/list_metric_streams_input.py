"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ListMetricStreamsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.list_metric_streams_max_results
    import capo_cloudwatch.types.next_token


class ListMetricStreamsInput(TypedDict, closed=True):
    next_token: NotRequired["capo_cloudwatch.types.next_token.NextToken"]
    """<p>Include this value, if it was returned by the previous call, to get the next set of metric streams.</p>"""
    max_results: NotRequired[
        "capo_cloudwatch.types.list_metric_streams_max_results.ListMetricStreamsMaxResults"
    ]
    """<p>The maximum number of results to return in one operation.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListMetricStreamsInput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListMetricStreamsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListMetricStreamsInput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
