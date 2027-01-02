"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEfsAccessPointRootDirectoryCreationInfoDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEfsAccessPointRootDirectoryCreationInfoDetails(TypedDict, closed=True):
    owner_gid: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Specifies the POSIX group ID to apply to the root directory. </p>"""
    owner_uid: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Specifies the POSIX user ID to apply to the root directory. </p>"""
    permissions: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Specifies the POSIX permissions to apply to the root directory, in the format of an octal number representing the file's mode bits. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEfsAccessPointRootDirectoryCreationInfoDetails) -> dict:
    out: dict = {}
    if "owner_gid" in value:
        out["OwnerGid"] = value["owner_gid"]
    if "owner_uid" in value:
        out["OwnerUid"] = value["owner_uid"]
    if "permissions" in value:
        out["Permissions"] = value["permissions"]
    return out


def _deserialize_json(data: dict) -> AwsEfsAccessPointRootDirectoryCreationInfoDetails:
    out: AwsEfsAccessPointRootDirectoryCreationInfoDetails = {}  # type: ignore[typeddict-item]
    if data.get("OwnerGid") is not None:
        out["owner_gid"] = data["OwnerGid"]
    if data.get("OwnerUid") is not None:
        out["owner_uid"] = data["OwnerUid"]
    if data.get("Permissions") is not None:
        out["permissions"] = data["Permissions"]
    return out
