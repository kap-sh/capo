"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateSpaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.space_arn


class CreateSpaceResponse(TypedDict, closed=True):
    space_arn: NotRequired["capo_sagemaker.types.space_arn.SpaceArn"]
    """<p>The space's Amazon Resource Name (ARN).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateSpaceResponse:
    out: CreateSpaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("SpaceArn") is not None:
        out["space_arn"] = data["SpaceArn"]
    return out
