"""Generated from Smithy shape ``com.amazonaws.glue#GetResourcePoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.get_resource_policies_response_list
    import capo_glue.types.token


class GetResourcePoliciesResponse(TypedDict, closed=True):
    get_resource_policies_response_list: NotRequired[
        "capo_glue.types.get_resource_policies_response_list.GetResourcePoliciesResponseList"
    ]
    """<p>A list of the individual resource policies and the account-level resource policy.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if the returned list does not contain the last resource policy available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResourcePoliciesResponse:
    out: GetResourcePoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("GetResourcePoliciesResponseList") is not None:
        import capo_glue.types.get_resource_policies_response_list

        out["get_resource_policies_response_list"] = (
            capo_glue.types.get_resource_policies_response_list._deserialize_aws_json_1_1(
                data["GetResourcePoliciesResponseList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
