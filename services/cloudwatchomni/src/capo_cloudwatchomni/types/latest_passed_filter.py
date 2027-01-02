"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#LatestPassedFilter``."""

from typing_extensions import NotRequired, TypedDict


class LatestPassedFilter(TypedDict, closed=True):
    endpoint_arn: NotRequired["str"]
    """The ARN of an endpoint of the experiment's AgentCore runtime. Selects only runs whose target is this endpoint (TARGET_MISMATCH otherwise)."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LatestPassedFilter) -> dict:
    out: dict = {}
    if "endpoint_arn" in value:
        out["endpointArn"] = value["endpoint_arn"]
    return out


def _deserialize_cbor(data: dict) -> LatestPassedFilter:
    out: LatestPassedFilter = {}  # type: ignore[typeddict-item]
    if data.get("endpointArn") is not None:
        out["endpoint_arn"] = data["endpointArn"]
    return out
