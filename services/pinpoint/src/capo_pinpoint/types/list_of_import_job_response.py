"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfImportJobResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.import_job_response

ListOfImportJobResponse: TypeAlias = list[
    "capo_pinpoint.types.import_job_response.ImportJobResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfImportJobResponse:
    import capo_pinpoint.types.import_job_response

    out: ListOfImportJobResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.import_job_response._deserialize_json(item))
    return out
