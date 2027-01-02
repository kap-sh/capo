"""Generated from Smithy shape ``com.amazonaws.athena#GetWorkGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.work_group


class GetWorkGroupOutput(TypedDict, closed=True):
    work_group: NotRequired["capo_athena.types.work_group.WorkGroup"]
    """<p>Information about the workgroup.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkGroupOutput:
    out: GetWorkGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("WorkGroup") is not None:
        import capo_athena.types.work_group

        out["work_group"] = capo_athena.types.work_group._deserialize_json(
            data["WorkGroup"]
        )
    return out
