"""Generated from Smithy shape ``com.amazonaws.cloud9#DescribeEnvironmentMembershipsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloud9.types.environment_members_list
    import capo_cloud9.types.string


class DescribeEnvironmentMembershipsResult(TypedDict, closed=True):
    memberships: NotRequired[
        "capo_cloud9.types.environment_members_list.EnvironmentMembersList"
    ]
    """<p>Information about the environment members for the environment.</p>"""
    next_token: NotRequired["capo_cloud9.types.string.String"]
    """<p>If there are more than 25 items in the list, only the first 25 items are returned, along with a unique string called a <i>next token</i>. To get the next batch of items in the list, call this operation again, adding the next token to the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEnvironmentMembershipsResult:
    out: DescribeEnvironmentMembershipsResult = {}  # type: ignore[typeddict-item]
    if data.get("memberships") is not None:
        import capo_cloud9.types.environment_members_list

        out["memberships"] = (
            capo_cloud9.types.environment_members_list._deserialize_aws_json_1_1(
                data["memberships"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
