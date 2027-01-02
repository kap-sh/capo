"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncMedia``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transcribe.errors import SerializationError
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
def _serialize_aws_json_1_1(value: SyncMedia) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SyncMedia: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "MediaBytes" in value:
        import capo_transcribe.types.media_bytes_blob

        return {
            "MediaBytes": capo_transcribe.types.media_bytes_blob._serialize_aws_json_1_1(
                value["MediaBytes"]
            )
        }
    elif "MediaFileUri" in value:
        return {"MediaFileUri": value["MediaFileUri"]}
    else:
        raise SerializationError("SyncMedia: no variant present")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SyncMedia) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SyncMedia: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "MediaBytes" in value:
        import capo_transcribe.types.media_bytes_blob

        return {
            "MediaBytes": capo_transcribe.types.media_bytes_blob._serialize_cbor(
                value["MediaBytes"]
            )
        }
    elif "MediaFileUri" in value:
        return {"MediaFileUri": value["MediaFileUri"]}
    else:
        raise SerializationError("SyncMedia: no variant present")
