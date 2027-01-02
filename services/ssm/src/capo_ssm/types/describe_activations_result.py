"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeActivationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.activation_list
    import capo_ssm.types.next_token


class DescribeActivationsResult(TypedDict, closed=True):
    activation_list: NotRequired["capo_ssm.types.activation_list.ActivationList"]
    """<p>A list of activations for your Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. Use this token to get the next set of results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeActivationsResult:
    out: DescribeActivationsResult = {}  # type: ignore[typeddict-item]
    if data.get("ActivationList") is not None:
        import capo_ssm.types.activation_list

        out["activation_list"] = (
            capo_ssm.types.activation_list._deserialize_aws_json_1_1(
                data["ActivationList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
