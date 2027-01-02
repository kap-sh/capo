"""Generated from Smithy shape ``com.amazonaws.appstream#DescribeImagePermissionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.name
    import capo_appstream.types.shared_image_permissions_list
    import capo_appstream.types.string


class DescribeImagePermissionsResult(TypedDict, closed=True):
    name: NotRequired["capo_appstream.types.name.Name"]
    """<p>The name of the private image.</p>"""
    shared_image_permissions_list: NotRequired[
        "capo_appstream.types.shared_image_permissions_list.SharedImagePermissionsList"
    ]
    """<p>The permissions for a private image that you own. </p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeImagePermissionsResult:
    out: DescribeImagePermissionsResult = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("SharedImagePermissionsList") is not None:
        import capo_appstream.types.shared_image_permissions_list

        out["shared_image_permissions_list"] = (
            capo_appstream.types.shared_image_permissions_list._deserialize_aws_json_1_1(
                data["SharedImagePermissionsList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeImagePermissionsResult:
    out: DescribeImagePermissionsResult = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("SharedImagePermissionsList") is not None:
        import capo_appstream.types.shared_image_permissions_list

        out["shared_image_permissions_list"] = (
            capo_appstream.types.shared_image_permissions_list._deserialize_cbor(
                data["SharedImagePermissionsList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
