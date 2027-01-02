"""Generated from Smithy shape ``com.amazonaws.assurance#TaskList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.task

TaskList: TypeAlias = list["capo_assurance.types.task.Task"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TaskList:
    import capo_assurance.types.task

    out: TaskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.task._deserialize_cbor(item))
    return out


def _redact_sensitive(value: TaskList) -> list[Any]:
    import capo_assurance.types.task

    return [capo_assurance.types.task._redact_sensitive(item) for item in value]
