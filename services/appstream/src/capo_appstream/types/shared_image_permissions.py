"""Generated from Smithy shape ``com.amazonaws.appstream#SharedImagePermissions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.aws_account_id
    import capo_appstream.types.image_permissions


class SharedImagePermissions(TypedDict, closed=True):
    shared_account_id: NotRequired["capo_appstream.types.aws_account_id.AwsAccountId"]
    """<p>The 12-digit identifier of the AWS account with which the image is shared.</p>"""
    image_permissions: NotRequired[
        "capo_appstream.types.image_permissions.ImagePermissions"
    ]
    """<p>Describes the permissions for a shared image.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SharedImagePermissions:
    out: SharedImagePermissions = {}  # type: ignore[typeddict-item]
    if data.get("sharedAccountId") is not None:
        out["shared_account_id"] = data["sharedAccountId"]
    if data.get("imagePermissions") is not None:
        import capo_appstream.types.image_permissions

        out["image_permissions"] = (
            capo_appstream.types.image_permissions._deserialize_aws_json_1_1(
                data["imagePermissions"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SharedImagePermissions:
    out: SharedImagePermissions = {}  # type: ignore[typeddict-item]
    if data.get("sharedAccountId") is not None:
        out["shared_account_id"] = data["sharedAccountId"]
    if data.get("imagePermissions") is not None:
        import capo_appstream.types.image_permissions

        out["image_permissions"] = (
            capo_appstream.types.image_permissions._deserialize_cbor(
                data["imagePermissions"]
            )
        )
    return out
