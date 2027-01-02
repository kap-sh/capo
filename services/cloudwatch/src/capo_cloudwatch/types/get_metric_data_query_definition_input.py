"""Generated from Smithy shape ``com.amazonaws.cloudwatch#GetMetricDataQueryDefinitionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.definition_id


class GetMetricDataQueryDefinitionInput(TypedDict, closed=True):
    id: NotRequired["capo_cloudwatch.types.definition_id.DefinitionId"]
    """<p>The ID of the metric data query definition to retrieve.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetMetricDataQueryDefinitionInput) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetMetricDataQueryDefinitionInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "id" in value:
        pairs.append((f"{key_prefix}Id", str(value["id"])))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetMetricDataQueryDefinitionInput) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    return out
