"""Generated from Smithy shape ``com.amazonaws.iam#GetAccountAuthorizationDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.boolean_type
    import capo_iam.types.group_detail_list_type
    import capo_iam.types.managed_policy_detail_list_type
    import capo_iam.types.response_marker_type
    import capo_iam.types.role_detail_list_type
    import capo_iam.types.user_detail_list_type


class GetAccountAuthorizationDetailsResponse(TypedDict, closed=True):
    user_detail_list: NotRequired[
        "capo_iam.types.user_detail_list_type.userDetailListType"
    ]
    """<p>A list containing information about IAM users.</p>"""
    group_detail_list: NotRequired[
        "capo_iam.types.group_detail_list_type.groupDetailListType"
    ]
    """<p>A list containing information about IAM groups.</p>"""
    role_detail_list: NotRequired[
        "capo_iam.types.role_detail_list_type.roleDetailListType"
    ]
    """<p>A list containing information about IAM roles.</p>"""
    policies: NotRequired[
        "capo_iam.types.managed_policy_detail_list_type.ManagedPolicyDetailListType"
    ]
    """<p>A list containing information about managed policies.</p>"""
    is_truncated: "capo_iam.types.boolean_type.booleanType"
    """<p>A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the <code>Marker</code> request parameter to retrieve more items. Note that IAM might return fewer than the <code>MaxItems</code> number of results even when there are more results available. We recommend that you check <code>IsTruncated</code> after every call to ensure that you receive all your results.</p>"""
    marker: NotRequired["capo_iam.types.response_marker_type.responseMarkerType"]
    """<p>When <code>IsTruncated</code> is <code>true</code>, this element is present and contains the value to use for the <code>Marker</code> parameter in a subsequent pagination request.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetAccountAuthorizationDetailsResponse:
    out: GetAccountAuthorizationDetailsResponse = {}  # type: ignore[typeddict-item]
    child_user_detail_list = el.find("UserDetailList")
    if child_user_detail_list is not None:
        import capo_iam.types.user_detail_list_type

        out["user_detail_list"] = (
            capo_iam.types.user_detail_list_type._deserialize_query(
                child_user_detail_list
            )
        )
    child_group_detail_list = el.find("GroupDetailList")
    if child_group_detail_list is not None:
        import capo_iam.types.group_detail_list_type

        out["group_detail_list"] = (
            capo_iam.types.group_detail_list_type._deserialize_query(
                child_group_detail_list
            )
        )
    child_role_detail_list = el.find("RoleDetailList")
    if child_role_detail_list is not None:
        import capo_iam.types.role_detail_list_type

        out["role_detail_list"] = (
            capo_iam.types.role_detail_list_type._deserialize_query(
                child_role_detail_list
            )
        )
    child_policies = el.find("Policies")
    if child_policies is not None:
        import capo_iam.types.managed_policy_detail_list_type

        out["policies"] = (
            capo_iam.types.managed_policy_detail_list_type._deserialize_query(
                child_policies
            )
        )
    child_is_truncated = el.find("IsTruncated")
    if child_is_truncated is not None:
        out["is_truncated"] = (child_is_truncated.text or "").lower() == "true"
    else:
        out["is_truncated"] = False
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
