"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetImportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.import_job_response


class GetImportJobResponse(TypedDict, closed=True):
    import_job_response: NotRequired[
        "capo_pinpoint.types.import_job_response.ImportJobResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetImportJobResponse:
    out: GetImportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImportJobResponse") is not None:
        import capo_pinpoint.types.import_job_response

        out["import_job_response"] = (
            capo_pinpoint.types.import_job_response._deserialize_json(
                data["ImportJobResponse"]
            )
        )
    return out
