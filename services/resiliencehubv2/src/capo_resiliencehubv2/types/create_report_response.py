"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#CreateReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.report_generation_result


class CreateReportResponse(TypedDict, closed=True):
    report_generation_result: (
        "capo_resiliencehubv2.types.report_generation_result.ReportGenerationResult"
    )
    """<p>The result of the report generation request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateReportResponse:
    out: CreateReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("reportGenerationResult") is not None:
        import capo_resiliencehubv2.types.report_generation_result

        out["report_generation_result"] = (
            capo_resiliencehubv2.types.report_generation_result._deserialize_json(
                data["reportGenerationResult"]
            )
        )
    else:
        raise DeserializationError(
            "CreateReportResponse.report_generation_result required"
        )
    return out
