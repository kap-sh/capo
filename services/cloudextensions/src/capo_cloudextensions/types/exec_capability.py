"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ExecCapability``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.arg_list
    import capo_cloudextensions.types.integer_1_10
    import capo_cloudextensions.types.string_1_512


class ExecCapability(TypedDict, closed=True):
    command: "capo_cloudextensions.types.string_1_512.String_1_512"
    """The command to execute."""
    args: NotRequired["capo_cloudextensions.types.arg_list.ArgList"]
    """Arguments passed to the command."""
    timeout_in_seconds: NotRequired[
        "capo_cloudextensions.types.integer_1_10.Integer_1_10"
    ]
    """Maximum time in seconds the command is allowed to run before being terminated."""


# --- restJson1 ser/de ---
def serialize_json(value: ExecCapability) -> dict:
    out: dict = {}
    out["command"] = value["command"]
    if "args" in value:
        import capo_cloudextensions.types.arg_list

        out["args"] = capo_cloudextensions.types.arg_list.serialize_json(value["args"])
    if "timeout_in_seconds" in value:
        out["timeoutInSeconds"] = value["timeout_in_seconds"]
    return out


def deserialize_json(data: dict) -> ExecCapability:
    out: ExecCapability = {}  # type: ignore[typeddict-item]
    if data.get("command") is not None:
        out["command"] = data["command"]
    else:
        out["command"] = ""
    if data.get("args") is not None:
        import capo_cloudextensions.types.arg_list

        out["args"] = capo_cloudextensions.types.arg_list.deserialize_json(data["args"])
    if data.get("timeoutInSeconds") is not None:
        out["timeout_in_seconds"] = data["timeoutInSeconds"]
    return out
