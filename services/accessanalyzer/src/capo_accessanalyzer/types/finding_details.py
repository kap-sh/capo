"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#FindingDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_accessanalyzer.errors import DeserializationError
from capo_accessanalyzer.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_accessanalyzer.types.external_access_details
    import capo_accessanalyzer.types.internal_access_details
    import capo_accessanalyzer.types.unused_iam_role_details
    import capo_accessanalyzer.types.unused_iam_user_access_key_details
    import capo_accessanalyzer.types.unused_iam_user_password_details
    import capo_accessanalyzer.types.unused_permission_details


class FindingDetailsInternalAccessDetailsMember(TypedDict, closed=True):
    internalAccessDetails: (
        "capo_accessanalyzer.types.internal_access_details.InternalAccessDetails"
    )


class FindingDetailsExternalAccessDetailsMember(TypedDict, closed=True):
    externalAccessDetails: (
        "capo_accessanalyzer.types.external_access_details.ExternalAccessDetails"
    )


class FindingDetailsUnusedPermissionDetailsMember(TypedDict, closed=True):
    unusedPermissionDetails: (
        "capo_accessanalyzer.types.unused_permission_details.UnusedPermissionDetails"
    )


class FindingDetailsUnusedIamUserAccessKeyDetailsMember(TypedDict, closed=True):
    unusedIamUserAccessKeyDetails: "capo_accessanalyzer.types.unused_iam_user_access_key_details.UnusedIamUserAccessKeyDetails"


class FindingDetailsUnusedIamRoleDetailsMember(TypedDict, closed=True):
    unusedIamRoleDetails: (
        "capo_accessanalyzer.types.unused_iam_role_details.UnusedIamRoleDetails"
    )


class FindingDetailsUnusedIamUserPasswordDetailsMember(TypedDict, closed=True):
    unusedIamUserPasswordDetails: "capo_accessanalyzer.types.unused_iam_user_password_details.UnusedIamUserPasswordDetails"


FindingDetails: TypeAlias = (
    FindingDetailsInternalAccessDetailsMember
    | FindingDetailsExternalAccessDetailsMember
    | FindingDetailsUnusedPermissionDetailsMember
    | FindingDetailsUnusedIamUserAccessKeyDetailsMember
    | FindingDetailsUnusedIamRoleDetailsMember
    | FindingDetailsUnusedIamUserPasswordDetailsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingDetails:
    if data.get("internalAccessDetails") is not None:
        import capo_accessanalyzer.types.internal_access_details

        return {
            "internalAccessDetails": capo_accessanalyzer.types.internal_access_details._deserialize_json(
                data["internalAccessDetails"]
            )
        }
    elif data.get("externalAccessDetails") is not None:
        import capo_accessanalyzer.types.external_access_details

        return {
            "externalAccessDetails": capo_accessanalyzer.types.external_access_details._deserialize_json(
                data["externalAccessDetails"]
            )
        }
    elif data.get("unusedPermissionDetails") is not None:
        import capo_accessanalyzer.types.unused_permission_details

        return {
            "unusedPermissionDetails": capo_accessanalyzer.types.unused_permission_details._deserialize_json(
                data["unusedPermissionDetails"]
            )
        }
    elif data.get("unusedIamUserAccessKeyDetails") is not None:
        import capo_accessanalyzer.types.unused_iam_user_access_key_details

        return {
            "unusedIamUserAccessKeyDetails": capo_accessanalyzer.types.unused_iam_user_access_key_details._deserialize_json(
                data["unusedIamUserAccessKeyDetails"]
            )
        }
    elif data.get("unusedIamRoleDetails") is not None:
        import capo_accessanalyzer.types.unused_iam_role_details

        return {
            "unusedIamRoleDetails": capo_accessanalyzer.types.unused_iam_role_details._deserialize_json(
                data["unusedIamRoleDetails"]
            )
        }
    elif data.get("unusedIamUserPasswordDetails") is not None:
        import capo_accessanalyzer.types.unused_iam_user_password_details

        return {
            "unusedIamUserPasswordDetails": capo_accessanalyzer.types.unused_iam_user_password_details._deserialize_json(
                data["unusedIamUserPasswordDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FindingDetails: no recognized variant key")
