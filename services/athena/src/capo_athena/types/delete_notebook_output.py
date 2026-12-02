"""Generated from Smithy shape ``com.amazonaws.athena#DeleteNotebookOutput``."""

from typing_extensions import TypedDict


class DeleteNotebookOutput(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: DeleteNotebookOutput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteNotebookOutput:
    out: DeleteNotebookOutput = {}  # type: ignore[typeddict-item]
    return out
