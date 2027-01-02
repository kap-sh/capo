"""Generated from Smithy shape ``com.amazonaws.inspector2#BatchGetFindingDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.finding_details
    import capo_inspector2.types.finding_details_error_list


class BatchGetFindingDetailsResponse(TypedDict, closed=True):
    finding_details: NotRequired["capo_inspector2.types.finding_details.FindingDetails"]
    """<p>A finding's vulnerability details.</p>"""
    errors: NotRequired[
        "capo_inspector2.types.finding_details_error_list.FindingDetailsErrorList"
    ]
    """<p>Error information for findings that details could not be returned for.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetFindingDetailsResponse:
    out: BatchGetFindingDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("findingDetails") is not None:
        import capo_inspector2.types.finding_details

        out["finding_details"] = (
            capo_inspector2.types.finding_details._deserialize_json(
                data["findingDetails"]
            )
        )
    if data.get("errors") is not None:
        import capo_inspector2.types.finding_details_error_list

        out["errors"] = (
            capo_inspector2.types.finding_details_error_list._deserialize_json(
                data["errors"]
            )
        )
    return out
