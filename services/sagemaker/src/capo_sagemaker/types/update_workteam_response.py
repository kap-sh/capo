"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateWorkteamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.workteam


class UpdateWorkteamResponse(TypedDict, closed=True):
    workteam: NotRequired["capo_sagemaker.types.workteam.Workteam"]
    """<p>A <code>Workteam</code> object that describes the updated work team.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateWorkteamResponse:
    out: UpdateWorkteamResponse = {}  # type: ignore[typeddict-item]
    if data.get("Workteam") is not None:
        import capo_sagemaker.types.workteam

        out["workteam"] = capo_sagemaker.types.workteam._deserialize_aws_json_1_1(
            data["Workteam"]
        )
    return out
