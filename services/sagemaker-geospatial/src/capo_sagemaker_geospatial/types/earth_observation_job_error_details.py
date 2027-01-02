"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#EarthObservationJobErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.earth_observation_job_error_type


class EarthObservationJobErrorDetails(TypedDict, closed=True):
    type: NotRequired[
        "capo_sagemaker_geospatial.types.earth_observation_job_error_type.EarthObservationJobErrorType"
    ]
    """<p>The type of error in an Earth Observation job.</p>"""
    message: NotRequired["str"]
    """<p>A detailed message describing the error in an Earth Observation job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EarthObservationJobErrorDetails:
    out: EarthObservationJobErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
