"""Generated from Smithy shape ``com.amazonaws.cloudwatch#GetResourceMetricsConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.resource_arn


class GetResourceMetricsConfigurationInput(TypedDict, closed=True):
    resource_arn: NotRequired["capo_cloudwatch.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services resource to retrieve the resource metrics configuration for.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetResourceMetricsConfigurationInput) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetResourceMetricsConfigurationInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetResourceMetricsConfigurationInput) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceArn"] = value["resource_arn"]
    return out
