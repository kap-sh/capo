"""Generated from Smithy shape ``com.amazonaws.comprehend#ListDominantLanguageDetectionJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.dominant_language_detection_job_properties_list
    import capo_comprehend.types.string


class ListDominantLanguageDetectionJobsResponse(TypedDict, closed=True):
    dominant_language_detection_job_properties_list: NotRequired[
        "capo_comprehend.types.dominant_language_detection_job_properties_list.DominantLanguageDetectionJobPropertiesList"
    ]
    """<p>A list containing the properties of each job that is returned.</p>"""
    next_token: NotRequired["capo_comprehend.types.string.String"]
    """<p>Identifies the next page of results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDominantLanguageDetectionJobsResponse:
    out: ListDominantLanguageDetectionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DominantLanguageDetectionJobPropertiesList") is not None:
        import capo_comprehend.types.dominant_language_detection_job_properties_list

        out["dominant_language_detection_job_properties_list"] = (
            capo_comprehend.types.dominant_language_detection_job_properties_list._deserialize_aws_json_1_1(
                data["DominantLanguageDetectionJobPropertiesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListDominantLanguageDetectionJobsResponse:
    out: ListDominantLanguageDetectionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DominantLanguageDetectionJobPropertiesList") is not None:
        import capo_comprehend.types.dominant_language_detection_job_properties_list

        out["dominant_language_detection_job_properties_list"] = (
            capo_comprehend.types.dominant_language_detection_job_properties_list._deserialize_cbor(
                data["DominantLanguageDetectionJobPropertiesList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
