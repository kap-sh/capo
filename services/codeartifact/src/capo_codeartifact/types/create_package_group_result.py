"""Generated from Smithy shape ``com.amazonaws.codeartifact#CreatePackageGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.package_group_description


class CreatePackageGroupResult(TypedDict, closed=True):
    package_group: NotRequired[
        "capo_codeartifact.types.package_group_description.PackageGroupDescription"
    ]
    """<p> Information about the created package group after processing the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePackageGroupResult:
    out: CreatePackageGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("packageGroup") is not None:
        import capo_codeartifact.types.package_group_description

        out["package_group"] = (
            capo_codeartifact.types.package_group_description._deserialize_json(
                data["packageGroup"]
            )
        )
    return out
