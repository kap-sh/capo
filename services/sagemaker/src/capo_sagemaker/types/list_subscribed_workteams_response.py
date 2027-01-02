"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListSubscribedWorkteamsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.subscribed_workteams


class ListSubscribedWorkteamsResponse(TypedDict, closed=True):
    subscribed_workteams: NotRequired[
        "capo_sagemaker.types.subscribed_workteams.SubscribedWorkteams"
    ]
    """<p>An array of <code>Workteam</code> objects, each describing a work team.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon SageMaker returns this token. To retrieve the next set of work teams, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSubscribedWorkteamsResponse:
    out: ListSubscribedWorkteamsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SubscribedWorkteams") is not None:
        import capo_sagemaker.types.subscribed_workteams

        out["subscribed_workteams"] = (
            capo_sagemaker.types.subscribed_workteams._deserialize_aws_json_1_1(
                data["SubscribedWorkteams"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
