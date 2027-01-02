"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#FunctionArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.function_arn

FunctionArns: TypeAlias = list["capo_compute_optimizer.types.function_arn.FunctionArn"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FunctionArns) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FunctionArns) -> list:
    return list(value)
