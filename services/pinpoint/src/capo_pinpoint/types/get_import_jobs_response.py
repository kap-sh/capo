"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetImportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.import_jobs_response


class GetImportJobsResponse(TypedDict, closed=True):
    import_jobs_response: NotRequired[
        "capo_pinpoint.types.import_jobs_response.ImportJobsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetImportJobsResponse:
    out: GetImportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImportJobsResponse") is not None:
        import capo_pinpoint.types.import_jobs_response

        out["import_jobs_response"] = (
            capo_pinpoint.types.import_jobs_response._deserialize_json(
                data["ImportJobsResponse"]
            )
        )
    return out
