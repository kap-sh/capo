"""Generated from Smithy shape ``com.amazonaws.transcribe#SyncOutputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_transcribe.types.uri


class SyncOutputConfiguration(TypedDict, closed=True):
    output_media_file_uri: "capo_transcribe.types.uri.Uri"
    """<p>The Amazon S3 location where you want your transcript written. For example:</p> <ul> <li> <p> <code>s3://amzn-s3-demo-bucket/my-transcript.json</code> </p> </li> <li> <p> <code>s3://amzn-s3-demo-bucket/transcripts/</code> </p> </li> </ul> <p>If the location ends with an object key, Amazon Transcribe writes the transcript to that key. If it is a bucket or ends with a forward slash (<code>/</code>), it's treated as a prefix, and Amazon Transcribe writes the transcript under it to a file named with the request ID of your call and a <code>.json</code> extension.</p> <p>If you use <code>ContentRedaction</code>, Amazon Transcribe writes the redacted transcript to the same location and adds <code>redacted-</code> before the file name (for example, <code>redacted-my-transcript.json</code>). With <code>redacted_and_unredacted</code>, Amazon Transcribe writes both files.</p> <p>If an object already exists at that key, Amazon Transcribe overwrites it.</p> <p>In a response, this is the location where Amazon Transcribe wrote your transcript. If you requested <code>redacted_and_unredacted</code> output, this is the location of the unredacted transcript.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SyncOutputConfiguration) -> dict:
    out: dict = {}
    out["OutputMediaFileUri"] = value["output_media_file_uri"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SyncOutputConfiguration:
    out: SyncOutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("OutputMediaFileUri") is not None:
        out["output_media_file_uri"] = data["OutputMediaFileUri"]
    else:
        out["output_media_file_uri"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SyncOutputConfiguration) -> dict:
    out: dict = {}
    out["OutputMediaFileUri"] = value["output_media_file_uri"]
    return out


def _deserialize_cbor(data: dict) -> SyncOutputConfiguration:
    out: SyncOutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("OutputMediaFileUri") is not None:
        out["output_media_file_uri"] = data["OutputMediaFileUri"]
    else:
        out["output_media_file_uri"] = ""
    return out
