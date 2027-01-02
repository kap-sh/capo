"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeWorkteamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.workteam


class DescribeWorkteamResponse(TypedDict, closed=True):
    workteam: NotRequired["capo_sagemaker.types.workteam.Workteam"]
    """<p>A <code>Workteam</code> instance that contains information about the work team. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeWorkteamResponse:
    out: DescribeWorkteamResponse = {}  # type: ignore[typeddict-item]
    if data.get("Workteam") is not None:
        import capo_sagemaker.types.workteam

        out["workteam"] = capo_sagemaker.types.workteam._deserialize_aws_json_1_1(
            data["Workteam"]
        )
    return out
