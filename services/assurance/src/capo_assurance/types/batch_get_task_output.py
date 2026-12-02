"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetTaskOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.batch_get_task_error_list
    import capo_assurance.types.task_list


class BatchGetTaskOutput(TypedDict, closed=True):
    tasks: "capo_assurance.types.task_list.TaskList"
    """<p>The list of tasks.</p>"""
    errors: "capo_assurance.types.batch_get_task_error_list.BatchGetTaskErrorList"
    """<p>The entries for requested tasks that the operation could not return. Empty when the operation returned all of them; a request in which every task failed still succeeds.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetTaskOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.task_list

    out["tasks"] = capo_assurance.types.task_list.serialize_cbor(value["tasks"])
    import capo_assurance.types.batch_get_task_error_list

    out["errors"] = capo_assurance.types.batch_get_task_error_list.serialize_cbor(
        value["errors"]
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetTaskOutput:
    out: BatchGetTaskOutput = {}  # type: ignore[typeddict-item]
    if data.get("tasks") is not None:
        import capo_assurance.types.task_list

        out["tasks"] = capo_assurance.types.task_list.deserialize_cbor(data["tasks"])
    else:
        out["tasks"] = []
    if data.get("errors") is not None:
        import capo_assurance.types.batch_get_task_error_list

        out["errors"] = capo_assurance.types.batch_get_task_error_list.deserialize_cbor(
            data["errors"]
        )
    else:
        out["errors"] = []
    return out


def redact_sensitive(value: BatchGetTaskOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tasks" in value:
        import capo_assurance.types.task_list

        out["tasks"] = capo_assurance.types.task_list.redact_sensitive(value["tasks"])
    return out
