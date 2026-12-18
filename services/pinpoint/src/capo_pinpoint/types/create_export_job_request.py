"""Generated from Smithy shape ``com.amazonaws.pinpoint#CreateExportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.export_job_request


class CreateExportJobRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    export_job_request: NotRequired[
        "capo_pinpoint.types.export_job_request.ExportJobRequest"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: CreateExportJobRequest) -> dict:
    out: dict = {}
    if "export_job_request" in value:
        import capo_pinpoint.types.export_job_request

        out["ExportJobRequest"] = capo_pinpoint.types.export_job_request.serialize_json(
            value["export_job_request"]
        )
    return out


def deserialize_json(data: dict) -> CreateExportJobRequest:
    out: CreateExportJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("ExportJobRequest") is not None:
        import capo_pinpoint.types.export_job_request

        out["export_job_request"] = (
            capo_pinpoint.types.export_job_request.deserialize_json(
                data["ExportJobRequest"]
            )
        )
    return out
