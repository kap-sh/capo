"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ExecutionParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.execution_parameter_key
    import capo_service_catalog.types.execution_parameter_value_list

ExecutionParameterMap: TypeAlias = dict[
    "capo_service_catalog.types.execution_parameter_key.ExecutionParameterKey",
    "capo_service_catalog.types.execution_parameter_value_list.ExecutionParameterValueList",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: ExecutionParameterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_service_catalog.types.execution_parameter_value_list

        out[key] = (
            capo_service_catalog.types.execution_parameter_value_list._serialize_aws_json_1_1(
                value
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: ExecutionParameterMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_service_catalog.types.execution_parameter_value_list

        out[key] = (
            capo_service_catalog.types.execution_parameter_value_list._serialize_cbor(
                value
            )
        )
    return out
