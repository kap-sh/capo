"""Generated from Smithy shape ``com.amazonaws.directoryservice#DirectoryDescriptions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.directory_description

DirectoryDescriptions: TypeAlias = list[
    "capo_directory_service.types.directory_description.DirectoryDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DirectoryDescriptions:
    import capo_directory_service.types.directory_description

    out: DirectoryDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.directory_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DirectoryDescriptions:
    import capo_directory_service.types.directory_description

    out: DirectoryDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.directory_description._deserialize_cbor(item)
        )
    return out


def _redact_sensitive(value: DirectoryDescriptions) -> list[Any]:
    import capo_directory_service.types.directory_description

    return [
        capo_directory_service.types.directory_description._redact_sensitive(item)
        for item in value
    ]
