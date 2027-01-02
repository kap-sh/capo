"""Generated from Smithy shape ``com.amazonaws.workdocs#CommentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.comment

CommentList: TypeAlias = list["capo_workdocs.types.comment.Comment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CommentList:
    import capo_workdocs.types.comment

    out: CommentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workdocs.types.comment._deserialize_json(item))
    return out


def _redact_sensitive(value: CommentList) -> list[Any]:
    import capo_workdocs.types.comment

    return [capo_workdocs.types.comment._redact_sensitive(item) for item in value]
