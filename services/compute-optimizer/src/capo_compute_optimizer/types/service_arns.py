"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ServiceArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.service_arn

ServiceArns: TypeAlias = list["capo_compute_optimizer.types.service_arn.ServiceArn"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ServiceArns) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceArns) -> list:
    return list(value)
