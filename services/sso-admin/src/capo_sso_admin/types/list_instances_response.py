"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ListInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.instance_list
    import capo_sso_admin.types.token


class ListInstancesResponse(TypedDict, closed=True):
    instances: NotRequired["capo_sso_admin.types.instance_list.InstanceList"]
    """<p>Lists the IAM Identity Center instances that the caller has access to.</p>"""
    next_token: NotRequired["capo_sso_admin.types.token.Token"]
    """<p>The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make subsequent calls.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInstancesResponse:
    out: ListInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Instances") is not None:
        import capo_sso_admin.types.instance_list

        out["instances"] = capo_sso_admin.types.instance_list._deserialize_aws_json_1_1(
            data["Instances"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
