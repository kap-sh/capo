"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateDetectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.detector_id
    import capo_guardduty.types.unprocessed_data_sources_result


class CreateDetectorResponse(TypedDict, closed=True):
    detector_id: NotRequired["capo_guardduty.types.detector_id.DetectorId"]
    """<p>The unique ID of the created detector.</p>"""
    unprocessed_data_sources: NotRequired[
        "capo_guardduty.types.unprocessed_data_sources_result.UnprocessedDataSourcesResult"
    ]
    """<p>Specifies the data sources that couldn't be enabled when GuardDuty was enabled for the first time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDetectorResponse:
    out: CreateDetectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("detectorId") is not None:
        out["detector_id"] = data["detectorId"]
    if data.get("unprocessedDataSources") is not None:
        import capo_guardduty.types.unprocessed_data_sources_result

        out["unprocessed_data_sources"] = (
            capo_guardduty.types.unprocessed_data_sources_result._deserialize_json(
                data["unprocessedDataSources"]
            )
        )
    return out
