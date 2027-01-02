"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfExportJobResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.export_job_response

ListOfExportJobResponse: TypeAlias = list[
    "capo_pinpoint.types.export_job_response.ExportJobResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfExportJobResponse:
    import capo_pinpoint.types.export_job_response

    out: ListOfExportJobResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.export_job_response._deserialize_json(item))
    return out
