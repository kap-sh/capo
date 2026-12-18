"""Generated from Smithy shape ``com.amazonaws.athena#DeleteWorkGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.boxed_boolean
    import capo_athena.types.work_group_name


class DeleteWorkGroupInput(TypedDict, closed=True):
    work_group: "capo_athena.types.work_group_name.WorkGroupName"
    """<p>The unique name of the workgroup to delete.</p>"""
    recursive_delete_option: NotRequired["capo_athena.types.boxed_boolean.BoxedBoolean"]
    """<p>The option to delete the workgroup and its contents even if the workgroup contains any named queries, query executions, or notebooks.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteWorkGroupInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteWorkGroupInput:
    out: DeleteWorkGroupInput = {}  # type: ignore[typeddict-item]
    if data.get("WorkGroup") is not None:
        out["work_group"] = data["WorkGroup"]
    else:
        out["work_group"] = ""
    if data.get("RecursiveDeleteOption") is not None:
        out["recursive_delete_option"] = data["RecursiveDeleteOption"]
    return out
