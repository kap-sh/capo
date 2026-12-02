"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncMedia``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transcribe.errors import DeserializationError, SerializationError
from capo_transcribe.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_transcribe.types.media_bytes_blob
    import capo_transcribe.types.uri


class SyncMediaMediaBytesMember(TypedDict, closed=True):
    MediaBytes: "capo_transcribe.types.media_bytes_blob.MediaBytesBlob"


class SyncMediaMediaFileUriMember(TypedDict, closed=True):
    MediaFileUri: "capo_transcribe.types.uri.Uri"


SyncMedia: TypeAlias = (
    SyncMediaMediaBytesMember | SyncMediaMediaFileUriMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SyncMedia) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SyncMedia: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "MediaBytes" in value:
        import capo_transcribe.types.media_bytes_blob

        return {
            "MediaBytes": capo_transcribe.types.media_bytes_blob.serialize_aws_json_1_1(
                value["MediaBytes"]
            )
        }
    elif "MediaFileUri" in value:
        return {"MediaFileUri": value["MediaFileUri"]}
    else:
        raise SerializationError("SyncMedia: no variant present")


def deserialize_aws_json_1_1(data: dict) -> SyncMedia:
    if data.get("MediaBytes") is not None:
        import capo_transcribe.types.media_bytes_blob

        return {
            "MediaBytes": capo_transcribe.types.media_bytes_blob.deserialize_aws_json_1_1(
                data["MediaBytes"]
            )
        }
    elif data.get("MediaFileUri") is not None:
        return {"MediaFileUri": data["MediaFileUri"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SyncMedia: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SyncMedia) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SyncMedia: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "MediaBytes" in value:
        import capo_transcribe.types.media_bytes_blob

        return {
            "MediaBytes": capo_transcribe.types.media_bytes_blob.serialize_cbor(
                value["MediaBytes"]
            )
        }
    elif "MediaFileUri" in value:
        return {"MediaFileUri": value["MediaFileUri"]}
    else:
        raise SerializationError("SyncMedia: no variant present")


def deserialize_cbor(data: dict) -> SyncMedia:
    if data.get("MediaBytes") is not None:
        import capo_transcribe.types.media_bytes_blob

        return {
            "MediaBytes": capo_transcribe.types.media_bytes_blob.deserialize_cbor(
                data["MediaBytes"]
            )
        }
    elif data.get("MediaFileUri") is not None:
        return {"MediaFileUri": data["MediaFileUri"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SyncMedia: no recognized variant key")
