"""Generated from Smithy shape ``com.amazonaws.kendraranking#DescribeRescoreExecutionPlanRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kendra_ranking.types.rescore_execution_plan_id


class DescribeRescoreExecutionPlanRequest(TypedDict, closed=True):
    id: "capo_kendra_ranking.types.rescore_execution_plan_id.RescoreExecutionPlanId"
    """<p>The identifier of the rescore execution plan that you want to get information on.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeRescoreExecutionPlanRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeRescoreExecutionPlanRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    return out
