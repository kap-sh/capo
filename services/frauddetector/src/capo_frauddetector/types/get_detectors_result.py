"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetDetectorsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.detector_list
    import capo_frauddetector.types.string


class GetDetectorsResult(TypedDict, closed=True):
    detectors: NotRequired["capo_frauddetector.types.detector_list.DetectorList"]
    """<p>The detectors.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next page token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDetectorsResult:
    out: GetDetectorsResult = {}  # type: ignore[typeddict-item]
    if data.get("detectors") is not None:
        import capo_frauddetector.types.detector_list

        out["detectors"] = (
            capo_frauddetector.types.detector_list._deserialize_aws_json_1_1(
                data["detectors"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
