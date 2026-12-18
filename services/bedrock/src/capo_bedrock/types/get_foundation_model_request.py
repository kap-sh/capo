"""Generated from Smithy shape ``com.amazonaws.bedrock#GetFoundationModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.get_foundation_model_identifier
    import capo_bedrock.types.project_identifier


class GetFoundationModelRequest(TypedDict, closed=True):
    model_identifier: "capo_bedrock.types.get_foundation_model_identifier.GetFoundationModelIdentifier"
    """<p>The model identifier. </p>"""
    project_identifier: NotRequired[
        "capo_bedrock.types.project_identifier.ProjectIdentifier"
    ]
    """<p>The ID or Amazon Resource Name (ARN) of a project. Amazon Bedrock uses the project's trusted access program participation when determining whether to return the model. The project must belong to your account in the same AWS Region and partition as the request.</p> <p>If you omit this parameter or specify <code>default</code>, Amazon Bedrock uses your account's participation, including organization inheritance.</p> <p>A project that doesn't exist or is archived causes a <code>ValidationException</code>. A model outside the project's available model catalog causes a <code>ResourceNotFoundException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetFoundationModelRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetFoundationModelRequest:
    out: GetFoundationModelRequest = {}  # type: ignore[typeddict-item]
    if data.get("modelIdentifier") is not None:
        out["model_identifier"] = data["modelIdentifier"]
    else:
        out["model_identifier"] = ""
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    return out
