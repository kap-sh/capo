"""Generated from Smithy shape ``com.amazonaws.greengrass#FunctionDefinitionVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_function
    import capo_greengrass.types.function_default_config


class FunctionDefinitionVersion(TypedDict, closed=True):
    default_config: NotRequired[
        "capo_greengrass.types.function_default_config.FunctionDefaultConfig"
    ]
    """The default configuration that applies to all Lambda functions in this function definition version. Individual Lambda functions can override these settings."""
    functions: NotRequired["capo_greengrass.types.__list_of_function.__listOfFunction"]
    """A list of Lambda functions in this function definition version."""


# --- restJson1 ser/de ---
def _serialize_json(value: FunctionDefinitionVersion) -> dict:
    out: dict = {}
    if "default_config" in value:
        import capo_greengrass.types.function_default_config

        out["DefaultConfig"] = (
            capo_greengrass.types.function_default_config._serialize_json(
                value["default_config"]
            )
        )
    if "functions" in value:
        import capo_greengrass.types.__list_of_function

        out["Functions"] = capo_greengrass.types.__list_of_function._serialize_json(
            value["functions"]
        )
    return out


def _deserialize_json(data: dict) -> FunctionDefinitionVersion:
    out: FunctionDefinitionVersion = {}  # type: ignore[typeddict-item]
    if data.get("DefaultConfig") is not None:
        import capo_greengrass.types.function_default_config

        out["default_config"] = (
            capo_greengrass.types.function_default_config._deserialize_json(
                data["DefaultConfig"]
            )
        )
    if data.get("Functions") is not None:
        import capo_greengrass.types.__list_of_function

        out["functions"] = capo_greengrass.types.__list_of_function._deserialize_json(
            data["Functions"]
        )
    return out
