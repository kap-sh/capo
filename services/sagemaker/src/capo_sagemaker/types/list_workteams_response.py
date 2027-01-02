"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListWorkteamsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.workteams


class ListWorkteamsResponse(TypedDict, closed=True):
    workteams: NotRequired["capo_sagemaker.types.workteams.Workteams"]
    """<p>An array of <code>Workteam</code> objects, each describing a work team.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon SageMaker returns this token. To retrieve the next set of work teams, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListWorkteamsResponse:
    out: ListWorkteamsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Workteams") is not None:
        import capo_sagemaker.types.workteams

        out["workteams"] = capo_sagemaker.types.workteams._deserialize_aws_json_1_1(
            data["Workteams"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
