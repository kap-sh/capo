"""Generated from Smithy shape ``com.amazonaws.opensearch#PackageUserList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.package_user

PackageUserList: TypeAlias = list["capo_opensearch.types.package_user.PackageUser"]


# --- restJson1 ser/de ---
def _serialize_json(value: PackageUserList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PackageUserList:
    return [item for item in data if item is not None]
