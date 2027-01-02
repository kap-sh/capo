"""Generated from Smithy shape ``com.amazonaws.greengrass#FunctionDefaultExecutionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.function_isolation_mode
    import capo_greengrass.types.function_run_as_config


class FunctionDefaultExecutionConfig(TypedDict, closed=True):
    isolation_mode: NotRequired[
        "capo_greengrass.types.function_isolation_mode.FunctionIsolationMode"
    ]
    run_as: NotRequired[
        "capo_greengrass.types.function_run_as_config.FunctionRunAsConfig"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: FunctionDefaultExecutionConfig) -> dict:
    out: dict = {}
    if "isolation_mode" in value:
        import capo_greengrass.types.function_isolation_mode

        out["IsolationMode"] = (
            capo_greengrass.types.function_isolation_mode._serialize_json(
                value["isolation_mode"]
            )
        )
    if "run_as" in value:
        import capo_greengrass.types.function_run_as_config

        out["RunAs"] = capo_greengrass.types.function_run_as_config._serialize_json(
            value["run_as"]
        )
    return out


def _deserialize_json(data: dict) -> FunctionDefaultExecutionConfig:
    out: FunctionDefaultExecutionConfig = {}  # type: ignore[typeddict-item]
    if data.get("IsolationMode") is not None:
        import capo_greengrass.types.function_isolation_mode

        out["isolation_mode"] = (
            capo_greengrass.types.function_isolation_mode._deserialize_json(
                data["IsolationMode"]
            )
        )
    if data.get("RunAs") is not None:
        import capo_greengrass.types.function_run_as_config

        out["run_as"] = capo_greengrass.types.function_run_as_config._deserialize_json(
            data["RunAs"]
        )
    return out
