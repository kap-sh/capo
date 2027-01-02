"""Generated from Smithy shape ``com.amazonaws.workspacesweb#IconImageInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_workspaces_web.errors import SerializationError
from capo_workspaces_web.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_workspaces_web.types.icon_image
    import capo_workspaces_web.types.s3_uri


class IconImageInputBlobMember(TypedDict, closed=True):
    blob: "capo_workspaces_web.types.icon_image.IconImage"


class IconImageInputS3UriMember(TypedDict, closed=True):
    s3Uri: "capo_workspaces_web.types.s3_uri.S3Uri"


IconImageInput: TypeAlias = (
    IconImageInputBlobMember | IconImageInputS3UriMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IconImageInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IconImageInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "blob" in value:
        import capo_workspaces_web.types.icon_image

        return {
            "blob": capo_workspaces_web.types.icon_image._serialize_json(value["blob"])
        }
    elif "s3Uri" in value:
        return {"s3Uri": value["s3Uri"]}
    else:
        raise SerializationError("IconImageInput: no variant present")
