"""Generated from Smithy shape ``com.amazonaws.opensearch#UpdatePackageScopeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.package_id
    import capo_opensearch.types.package_scope_operation_enum
    import capo_opensearch.types.package_user_list


class UpdatePackageScopeResponse(TypedDict, closed=True):
    package_id: NotRequired["capo_opensearch.types.package_id.PackageID"]
    """<p> ID of the package whose scope was updated.</p>"""
    operation: NotRequired[
        "capo_opensearch.types.package_scope_operation_enum.PackageScopeOperationEnum"
    ]
    """<p>The operation that was performed on the package scope.</p>"""
    package_user_list: NotRequired[
        "capo_opensearch.types.package_user_list.PackageUserList"
    ]
    """<p> List of users who have access to the package after the scope update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdatePackageScopeResponse:
    out: UpdatePackageScopeResponse = {}  # type: ignore[typeddict-item]
    if data.get("PackageID") is not None:
        out["package_id"] = data["PackageID"]
    if data.get("Operation") is not None:
        import capo_opensearch.types.package_scope_operation_enum

        out["operation"] = (
            capo_opensearch.types.package_scope_operation_enum._deserialize_json(
                data["Operation"]
            )
        )
    if data.get("PackageUserList") is not None:
        import capo_opensearch.types.package_user_list

        out["package_user_list"] = (
            capo_opensearch.types.package_user_list._deserialize_json(
                data["PackageUserList"]
            )
        )
    return out
