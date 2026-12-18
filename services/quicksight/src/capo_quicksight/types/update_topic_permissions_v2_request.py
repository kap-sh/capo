"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateTopicPermissionsV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.topic_id
    import capo_quicksight.types.update_resource_permission_list


class UpdateTopicPermissionsV2Request(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the topic that you want to update the permissions for.</p>"""
    topic_id: "capo_quicksight.types.topic_id.TopicId"
    """<p>The ID of the topic that you want to modify. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    grant_permissions: NotRequired[
        "capo_quicksight.types.update_resource_permission_list.UpdateResourcePermissionList"
    ]
    """<p>The resource permissions that you want to grant to the topic.</p>"""
    revoke_permissions: NotRequired[
        "capo_quicksight.types.update_resource_permission_list.UpdateResourcePermissionList"
    ]
    """<p>The resource permissions that you want to revoke from the topic.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateTopicPermissionsV2Request) -> dict:
    out: dict = {}
    if "grant_permissions" in value:
        import capo_quicksight.types.update_resource_permission_list

        out["GrantPermissions"] = (
            capo_quicksight.types.update_resource_permission_list.serialize_json(
                value["grant_permissions"]
            )
        )
    if "revoke_permissions" in value:
        import capo_quicksight.types.update_resource_permission_list

        out["RevokePermissions"] = (
            capo_quicksight.types.update_resource_permission_list.serialize_json(
                value["revoke_permissions"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateTopicPermissionsV2Request:
    out: UpdateTopicPermissionsV2Request = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("TopicId") is not None:
        out["topic_id"] = data["TopicId"]
    else:
        out["topic_id"] = ""
    if data.get("GrantPermissions") is not None:
        import capo_quicksight.types.update_resource_permission_list

        out["grant_permissions"] = (
            capo_quicksight.types.update_resource_permission_list.deserialize_json(
                data["GrantPermissions"]
            )
        )
    if data.get("RevokePermissions") is not None:
        import capo_quicksight.types.update_resource_permission_list

        out["revoke_permissions"] = (
            capo_quicksight.types.update_resource_permission_list.deserialize_json(
                data["RevokePermissions"]
            )
        )
    return out
