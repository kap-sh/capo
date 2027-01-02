"""Generated from Smithy shape ``com.amazonaws.appstream#UpdateDirectoryConfigResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.directory_config


class UpdateDirectoryConfigResult(TypedDict, closed=True):
    directory_config: NotRequired[
        "capo_appstream.types.directory_config.DirectoryConfig"
    ]
    """<p>Information about the Directory Config object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateDirectoryConfigResult:
    out: UpdateDirectoryConfigResult = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryConfig") is not None:
        import capo_appstream.types.directory_config

        out["directory_config"] = (
            capo_appstream.types.directory_config._deserialize_aws_json_1_1(
                data["DirectoryConfig"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateDirectoryConfigResult:
    out: UpdateDirectoryConfigResult = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryConfig") is not None:
        import capo_appstream.types.directory_config

        out["directory_config"] = (
            capo_appstream.types.directory_config._deserialize_cbor(
                data["DirectoryConfig"]
            )
        )
    return out


def _redact_sensitive(value: UpdateDirectoryConfigResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "directory_config" in value:
        import capo_appstream.types.directory_config

        out["directory_config"] = (
            capo_appstream.types.directory_config._redact_sensitive(
                value["directory_config"]
            )
        )
    return out
