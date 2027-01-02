"""Generated from Smithy shape ``com.amazonaws.directoryservice#SharedDirectories``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.shared_directory

SharedDirectories: TypeAlias = list[
    "capo_directory_service.types.shared_directory.SharedDirectory"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SharedDirectories:
    import capo_directory_service.types.shared_directory

    out: SharedDirectories = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.shared_directory._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SharedDirectories:
    import capo_directory_service.types.shared_directory

    out: SharedDirectories = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.shared_directory._deserialize_cbor(item)
        )
    return out


def _redact_sensitive(value: SharedDirectories) -> list[Any]:
    import capo_directory_service.types.shared_directory

    return [
        capo_directory_service.types.shared_directory._redact_sensitive(item)
        for item in value
    ]
