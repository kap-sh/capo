"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeSubscribedWorkteamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.subscribed_workteam


class DescribeSubscribedWorkteamResponse(TypedDict, closed=True):
    subscribed_workteam: NotRequired[
        "capo_sagemaker.types.subscribed_workteam.SubscribedWorkteam"
    ]
    """<p>A <code>Workteam</code> instance that contains information about the work team.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSubscribedWorkteamResponse:
    out: DescribeSubscribedWorkteamResponse = {}  # type: ignore[typeddict-item]
    if data.get("SubscribedWorkteam") is not None:
        import capo_sagemaker.types.subscribed_workteam

        out["subscribed_workteam"] = (
            capo_sagemaker.types.subscribed_workteam._deserialize_aws_json_1_1(
                data["SubscribedWorkteam"]
            )
        )
    return out
