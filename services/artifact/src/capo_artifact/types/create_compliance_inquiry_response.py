"""Generated from Smithy shape ``com.amazonaws.artifact#CreateComplianceInquiryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.inquiry_summary
    import capo_artifact.types.tags_map


class CreateComplianceInquiryResponse(TypedDict, closed=True):
    compliance_inquiry_summary: NotRequired[
        "capo_artifact.types.inquiry_summary.InquirySummary"
    ]
    """<p>Summary information about the created compliance inquiry.</p>"""
    tags: NotRequired["capo_artifact.types.tags_map.TagsMap"]
    """<p>Tags associated with the compliance inquiry resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateComplianceInquiryResponse:
    out: CreateComplianceInquiryResponse = {}  # type: ignore[typeddict-item]
    if data.get("complianceInquirySummary") is not None:
        import capo_artifact.types.inquiry_summary

        out["compliance_inquiry_summary"] = (
            capo_artifact.types.inquiry_summary._deserialize_json(
                data["complianceInquirySummary"]
            )
        )
    if data.get("tags") is not None:
        import capo_artifact.types.tags_map

        out["tags"] = capo_artifact.types.tags_map._deserialize_json(data["tags"])
    return out
