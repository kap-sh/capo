"""Generated from Smithy shape ``com.amazonaws.cloudextensions#FileSystemCapability``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.access_mode_type
    import capo_cloudextensions.types.create_mode_type
    import capo_cloudextensions.types.path_list
    import capo_cloudextensions.types.string_0_255


class FileSystemCapability(TypedDict, closed=True):
    directory: NotRequired["capo_cloudextensions.types.string_0_255.String_0_255"]
    """A base directory path. If provided, grants access to this directory and its contents."""
    paths: NotRequired["capo_cloudextensions.types.path_list.PathList"]
    """Specific file paths to grant access to. Use when access to individual files is needed rather than an entire directory."""
    access_mode: "capo_cloudextensions.types.access_mode_type.AccessModeType"
    """The level of filesystem access requested."""
    create_mode: NotRequired[
        "capo_cloudextensions.types.create_mode_type.CreateModeType"
    ]
    """Controls the visibility of files created by the extension. Required when accessMode is READ_WRITE."""


# --- restJson1 ser/de ---
def serialize_json(value: FileSystemCapability) -> dict:
    out: dict = {}
    if "directory" in value:
        out["directory"] = value["directory"]
    if "paths" in value:
        import capo_cloudextensions.types.path_list

        out["paths"] = capo_cloudextensions.types.path_list.serialize_json(
            value["paths"]
        )
    import capo_cloudextensions.types.access_mode_type

    out["accessMode"] = capo_cloudextensions.types.access_mode_type.serialize_json(
        value["access_mode"]
    )
    if "create_mode" in value:
        import capo_cloudextensions.types.create_mode_type

        out["createMode"] = capo_cloudextensions.types.create_mode_type.serialize_json(
            value["create_mode"]
        )
    return out


def deserialize_json(data: dict) -> FileSystemCapability:
    out: FileSystemCapability = {}  # type: ignore[typeddict-item]
    if data.get("directory") is not None:
        out["directory"] = data["directory"]
    if data.get("paths") is not None:
        import capo_cloudextensions.types.path_list

        out["paths"] = capo_cloudextensions.types.path_list.deserialize_json(
            data["paths"]
        )
    if data.get("accessMode") is not None:
        import capo_cloudextensions.types.access_mode_type

        out["access_mode"] = (
            capo_cloudextensions.types.access_mode_type.deserialize_json(
                data["accessMode"]
            )
        )
    else:
        import typing

        out["access_mode"] = typing.cast(
            "capo_cloudextensions.types.access_mode_type.AccessModeType", ""
        )
    if data.get("createMode") is not None:
        import capo_cloudextensions.types.create_mode_type

        out["create_mode"] = (
            capo_cloudextensions.types.create_mode_type.deserialize_json(
                data["createMode"]
            )
        )
    return out
