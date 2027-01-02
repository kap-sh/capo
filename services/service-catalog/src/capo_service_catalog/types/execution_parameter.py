"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ExecutionParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.execution_parameter_key
    import capo_service_catalog.types.execution_parameter_type
    import capo_service_catalog.types.execution_parameter_value_list


class ExecutionParameter(TypedDict, closed=True):
    name: NotRequired[
        "capo_service_catalog.types.execution_parameter_key.ExecutionParameterKey"
    ]
    """<p>The name of the execution parameter.</p>"""
    type: NotRequired[
        "capo_service_catalog.types.execution_parameter_type.ExecutionParameterType"
    ]
    """<p>The execution parameter type.</p>"""
    default_values: NotRequired[
        "capo_service_catalog.types.execution_parameter_value_list.ExecutionParameterValueList"
    ]
    """<p>The default values for the execution parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExecutionParameter:
    out: ExecutionParameter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("DefaultValues") is not None:
        import capo_service_catalog.types.execution_parameter_value_list

        out["default_values"] = (
            capo_service_catalog.types.execution_parameter_value_list._deserialize_aws_json_1_1(
                data["DefaultValues"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ExecutionParameter:
    out: ExecutionParameter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("DefaultValues") is not None:
        import capo_service_catalog.types.execution_parameter_value_list

        out["default_values"] = (
            capo_service_catalog.types.execution_parameter_value_list._deserialize_cbor(
                data["DefaultValues"]
            )
        )
    return out
