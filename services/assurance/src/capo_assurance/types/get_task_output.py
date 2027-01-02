"""Generated from Smithy shape ``com.amazonaws.assurance#GetTaskOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError

if TYPE_CHECKING:
    import capo_assurance.types.task


class GetTaskOutput(TypedDict, closed=True):
    task: "capo_assurance.types.task.Task"
    """<p>The task.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetTaskOutput:
    out: GetTaskOutput = {}  # type: ignore[typeddict-item]
    if data.get("task") is not None:
        import capo_assurance.types.task

        out["task"] = capo_assurance.types.task._deserialize_cbor(data["task"])
    else:
        raise DeserializationError("GetTaskOutput.task required")
    return out


def _redact_sensitive(value: GetTaskOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "task" in value:
        import capo_assurance.types.task

        out["task"] = capo_assurance.types.task._redact_sensitive(value["task"])
    return out
