"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfSrtCallerSourceRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.srt_caller_source_request

__listOfSrtCallerSourceRequest: TypeAlias = list[
    "capo_medialive.types.srt_caller_source_request.SrtCallerSourceRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfSrtCallerSourceRequest) -> list:
    import capo_medialive.types.srt_caller_source_request

    out: list = []
    for item in value:
        out.append(capo_medialive.types.srt_caller_source_request._serialize_json(item))
    return out
