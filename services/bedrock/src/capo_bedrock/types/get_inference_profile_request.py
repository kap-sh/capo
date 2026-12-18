"""Generated from Smithy shape ``com.amazonaws.bedrock#GetInferenceProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.inference_profile_identifier
    import capo_bedrock.types.project_identifier


class GetInferenceProfileRequest(TypedDict, closed=True):
    inference_profile_identifier: (
        "capo_bedrock.types.inference_profile_identifier.InferenceProfileIdentifier"
    )
    """<p>The ID or Amazon Resource Name (ARN) of the inference profile.</p>"""
    project_identifier: NotRequired[
        "capo_bedrock.types.project_identifier.ProjectIdentifier"
    ]
    """<p>The ID or Amazon Resource Name (ARN) of a project. Amazon Bedrock uses the project's trusted access program participation when determining whether to return a system-defined inference profile. The project must belong to your account in the same AWS Region and partition as the request.</p> <p>If you omit this parameter or specify <code>default</code>, Amazon Bedrock uses your account's participation, including organization inheritance.</p> <p>A project that doesn't exist or is archived causes a <code>ValidationException</code>. Specifying a project other than <code>default</code> for an application inference profile also causes a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetInferenceProfileRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetInferenceProfileRequest:
    out: GetInferenceProfileRequest = {}  # type: ignore[typeddict-item]
    if data.get("inferenceProfileIdentifier") is not None:
        out["inference_profile_identifier"] = data["inferenceProfileIdentifier"]
    else:
        out["inference_profile_identifier"] = ""
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    return out
