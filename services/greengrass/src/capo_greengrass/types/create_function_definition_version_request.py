"""Generated from Smithy shape ``com.amazonaws.greengrass#CreateFunctionDefinitionVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_function
    import capo_greengrass.types.__string
    import capo_greengrass.types.function_default_config


class CreateFunctionDefinitionVersionRequest(TypedDict, closed=True):
    amzn_client_token: NotRequired["capo_greengrass.types.__string.__string"]
    """A client token used to correlate requests and responses."""
    default_config: NotRequired[
        "capo_greengrass.types.function_default_config.FunctionDefaultConfig"
    ]
    """The default configuration that applies to all Lambda functions in this function definition version. Individual Lambda functions can override these settings."""
    function_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the Lambda function definition."""
    functions: NotRequired["capo_greengrass.types.__list_of_function.__listOfFunction"]
    """A list of Lambda functions in this function definition version."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateFunctionDefinitionVersionRequest) -> dict:
    out: dict = {}
    if "default_config" in value:
        import capo_greengrass.types.function_default_config

        out["DefaultConfig"] = (
            capo_greengrass.types.function_default_config.serialize_json(
                value["default_config"]
            )
        )
    if "functions" in value:
        import capo_greengrass.types.__list_of_function

        out["Functions"] = capo_greengrass.types.__list_of_function.serialize_json(
            value["functions"]
        )
    return out


def deserialize_json(data: dict) -> CreateFunctionDefinitionVersionRequest:
    out: CreateFunctionDefinitionVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("DefaultConfig") is not None:
        import capo_greengrass.types.function_default_config

        out["default_config"] = (
            capo_greengrass.types.function_default_config.deserialize_json(
                data["DefaultConfig"]
            )
        )
    if data.get("FunctionDefinitionId") is not None:
        out["function_definition_id"] = data["FunctionDefinitionId"]
    else:
        out["function_definition_id"] = ""
    if data.get("Functions") is not None:
        import capo_greengrass.types.__list_of_function

        out["functions"] = capo_greengrass.types.__list_of_function.deserialize_json(
            data["Functions"]
        )
    return out
