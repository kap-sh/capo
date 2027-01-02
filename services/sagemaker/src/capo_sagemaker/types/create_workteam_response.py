"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateWorkteamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.workteam_arn


class CreateWorkteamResponse(TypedDict, closed=True):
    workteam_arn: NotRequired["capo_sagemaker.types.workteam_arn.WorkteamArn"]
    """<p>The Amazon Resource Name (ARN) of the work team. You can use this ARN to identify the work team.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWorkteamResponse:
    out: CreateWorkteamResponse = {}  # type: ignore[typeddict-item]
    if data.get("WorkteamArn") is not None:
        out["workteam_arn"] = data["WorkteamArn"]
    return out
