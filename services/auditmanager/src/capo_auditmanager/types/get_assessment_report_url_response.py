"""Generated from Smithy shape ``com.amazonaws.auditmanager#GetAssessmentReportUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.url


class GetAssessmentReportUrlResponse(TypedDict, closed=True):
    pre_signed_url: NotRequired["capo_auditmanager.types.url.URL"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAssessmentReportUrlResponse:
    out: GetAssessmentReportUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("preSignedUrl") is not None:
        import capo_auditmanager.types.url

        out["pre_signed_url"] = capo_auditmanager.types.url._deserialize_json(
            data["preSignedUrl"]
        )
    return out
