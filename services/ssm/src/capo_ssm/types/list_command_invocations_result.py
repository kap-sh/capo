"""Generated from Smithy shape ``com.amazonaws.ssm#ListCommandInvocationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.command_invocation_list
    import capo_ssm.types.next_token


class ListCommandInvocationsResult(TypedDict, closed=True):
    command_invocations: NotRequired[
        "capo_ssm.types.command_invocation_list.CommandInvocationList"
    ]
    """<p>(Optional) A list of all invocations. </p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>(Optional) The token for the next set of items to return. (You received this token from a previous call.)</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCommandInvocationsResult:
    out: ListCommandInvocationsResult = {}  # type: ignore[typeddict-item]
    if data.get("CommandInvocations") is not None:
        import capo_ssm.types.command_invocation_list

        out["command_invocations"] = (
            capo_ssm.types.command_invocation_list._deserialize_aws_json_1_1(
                data["CommandInvocations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
