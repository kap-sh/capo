"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribeDominantLanguageDetectionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.dominant_language_detection_job_properties


class DescribeDominantLanguageDetectionJobResponse(TypedDict, closed=True):
    dominant_language_detection_job_properties: NotRequired[
        "capo_comprehend.types.dominant_language_detection_job_properties.DominantLanguageDetectionJobProperties"
    ]
    """<p>An object that contains the properties associated with a dominant language detection job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeDominantLanguageDetectionJobResponse:
    out: DescribeDominantLanguageDetectionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("DominantLanguageDetectionJobProperties") is not None:
        import capo_comprehend.types.dominant_language_detection_job_properties

        out["dominant_language_detection_job_properties"] = (
            capo_comprehend.types.dominant_language_detection_job_properties._deserialize_aws_json_1_1(
                data["DominantLanguageDetectionJobProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeDominantLanguageDetectionJobResponse:
    out: DescribeDominantLanguageDetectionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("DominantLanguageDetectionJobProperties") is not None:
        import capo_comprehend.types.dominant_language_detection_job_properties

        out["dominant_language_detection_job_properties"] = (
            capo_comprehend.types.dominant_language_detection_job_properties._deserialize_cbor(
                data["DominantLanguageDetectionJobProperties"]
            )
        )
    return out
