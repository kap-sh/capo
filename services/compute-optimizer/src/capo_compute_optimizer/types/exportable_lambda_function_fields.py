"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ExportableLambdaFunctionFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.exportable_lambda_function_field

ExportableLambdaFunctionFields: TypeAlias = list[
    "capo_compute_optimizer.types.exportable_lambda_function_field.ExportableLambdaFunctionField"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExportableLambdaFunctionFields) -> list:
    import capo_compute_optimizer.types.exportable_lambda_function_field

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.exportable_lambda_function_field._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExportableLambdaFunctionFields) -> list:
    import capo_compute_optimizer.types.exportable_lambda_function_field

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.exportable_lambda_function_field._serialize_cbor(
                item
            )
        )
    return out
