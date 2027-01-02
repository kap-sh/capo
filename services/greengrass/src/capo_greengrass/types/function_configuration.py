"""Generated from Smithy shape ``com.amazonaws.greengrass#FunctionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__boolean
    import capo_greengrass.types.__integer
    import capo_greengrass.types.__string
    import capo_greengrass.types.encoding_type
    import capo_greengrass.types.function_configuration_environment


class FunctionConfiguration(TypedDict, closed=True):
    encoding_type: NotRequired["capo_greengrass.types.encoding_type.EncodingType"]
    """The expected encoding type of the input payload for the function. The default is ''json''."""
    environment: NotRequired[
        "capo_greengrass.types.function_configuration_environment.FunctionConfigurationEnvironment"
    ]
    """The environment configuration of the function."""
    exec_args: NotRequired["capo_greengrass.types.__string.__string"]
    """The execution arguments."""
    executable: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the function executable."""
    memory_size: NotRequired["capo_greengrass.types.__integer.__integer"]
    """The memory size, in KB, which the function requires. This setting is not applicable and should be cleared when you run the Lambda function without containerization."""
    pinned: NotRequired["capo_greengrass.types.__boolean.__boolean"]
    """True if the function is pinned. Pinned means the function is long-lived and starts when the core starts."""
    timeout: NotRequired["capo_greengrass.types.__integer.__integer"]
    """The allowed function execution time, after which Lambda should terminate the function. This timeout still applies to pinned Lambda functions for each request."""
    function_runtime_override: NotRequired["capo_greengrass.types.__string.__string"]
    """The Lambda runtime supported by Greengrass which is to be used instead of the one specified in the Lambda function."""


# --- restJson1 ser/de ---
def _serialize_json(value: FunctionConfiguration) -> dict:
    out: dict = {}
    if "encoding_type" in value:
        import capo_greengrass.types.encoding_type

        out["EncodingType"] = capo_greengrass.types.encoding_type._serialize_json(
            value["encoding_type"]
        )
    if "environment" in value:
        import capo_greengrass.types.function_configuration_environment

        out["Environment"] = (
            capo_greengrass.types.function_configuration_environment._serialize_json(
                value["environment"]
            )
        )
    if "exec_args" in value:
        out["ExecArgs"] = value["exec_args"]
    if "executable" in value:
        out["Executable"] = value["executable"]
    if "memory_size" in value:
        out["MemorySize"] = value["memory_size"]
    if "pinned" in value:
        out["Pinned"] = value["pinned"]
    if "timeout" in value:
        out["Timeout"] = value["timeout"]
    if "function_runtime_override" in value:
        out["FunctionRuntimeOverride"] = value["function_runtime_override"]
    return out


def _deserialize_json(data: dict) -> FunctionConfiguration:
    out: FunctionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EncodingType") is not None:
        import capo_greengrass.types.encoding_type

        out["encoding_type"] = capo_greengrass.types.encoding_type._deserialize_json(
            data["EncodingType"]
        )
    if data.get("Environment") is not None:
        import capo_greengrass.types.function_configuration_environment

        out["environment"] = (
            capo_greengrass.types.function_configuration_environment._deserialize_json(
                data["Environment"]
            )
        )
    if data.get("ExecArgs") is not None:
        out["exec_args"] = data["ExecArgs"]
    if data.get("Executable") is not None:
        out["executable"] = data["Executable"]
    if data.get("MemorySize") is not None:
        out["memory_size"] = data["MemorySize"]
    if data.get("Pinned") is not None:
        out["pinned"] = data["Pinned"]
    if data.get("Timeout") is not None:
        out["timeout"] = data["Timeout"]
    if data.get("FunctionRuntimeOverride") is not None:
        out["function_runtime_override"] = data["FunctionRuntimeOverride"]
    return out
