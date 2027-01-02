"""Generated from Smithy shape ``com.amazonaws.appstream#DirectoryConfigList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.directory_config

DirectoryConfigList: TypeAlias = list[
    "capo_appstream.types.directory_config.DirectoryConfig"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DirectoryConfigList:
    import capo_appstream.types.directory_config

    out: DirectoryConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_appstream.types.directory_config._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DirectoryConfigList:
    import capo_appstream.types.directory_config

    out: DirectoryConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.directory_config._deserialize_cbor(item))
    return out


def _redact_sensitive(value: DirectoryConfigList) -> list[Any]:
    import capo_appstream.types.directory_config

    return [
        capo_appstream.types.directory_config._redact_sensitive(item) for item in value
    ]
