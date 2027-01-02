"""Generated from Smithy shape ``com.amazonaws.deadline#LogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.log_driver
    import capo_deadline.types.log_error
    import capo_deadline.types.log_options
    import capo_deadline.types.log_parameters


class LogConfiguration(TypedDict, closed=True):
    log_driver: "capo_deadline.types.log_driver.LogDriver"
    """The log drivers for worker related logs."""
    options: NotRequired["capo_deadline.types.log_options.LogOptions"]
    """The options for a log driver."""
    parameters: NotRequired["capo_deadline.types.log_parameters.LogParameters"]
    """The parameters for the log configuration."""
    error: NotRequired["capo_deadline.types.log_error.LogError"]
    """The log configuration error details."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogConfiguration:
    out: LogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("logDriver") is not None:
        out["log_driver"] = data["logDriver"]
    else:
        out["log_driver"] = ""
    if data.get("options") is not None:
        import capo_deadline.types.log_options

        out["options"] = capo_deadline.types.log_options._deserialize_json(
            data["options"]
        )
    if data.get("parameters") is not None:
        import capo_deadline.types.log_parameters

        out["parameters"] = capo_deadline.types.log_parameters._deserialize_json(
            data["parameters"]
        )
    if data.get("error") is not None:
        out["error"] = data["error"]
    return out
