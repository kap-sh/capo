"""Generated from Smithy shape ``com.amazonaws.cloudwatch#GetMetricStreamInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.metric_stream_name


class GetMetricStreamInput(TypedDict, closed=True):
    name: NotRequired["capo_cloudwatch.types.metric_stream_name.MetricStreamName"]
    """<p>The name of the metric stream to retrieve information about.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetMetricStreamInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetMetricStreamInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        pairs.append((f"{key_prefix}Name", str(value["name"])))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetMetricStreamInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out
