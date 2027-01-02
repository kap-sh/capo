"""Generated from Smithy shape ``com.amazonaws.rekognition#StopProjectVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.project_version_status


class StopProjectVersionResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_rekognition.types.project_version_status.ProjectVersionStatus"
    ]
    """<p>The current status of the stop operation. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StopProjectVersionResponse:
    out: StopProjectVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_rekognition.types.project_version_status

        out["status"] = (
            capo_rekognition.types.project_version_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
