"""Generated from Smithy shape ``com.amazonaws.mailmanager#GetArchiveMessageResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.archive_message_thread
    import capo_mailmanager.types.envelope
    import capo_mailmanager.types.metadata
    import capo_mailmanager.types.s3_presigned_url


class GetArchiveMessageResponse(TypedDict, closed=True):
    message_download_link: NotRequired[
        "capo_mailmanager.types.s3_presigned_url.S3PresignedURL"
    ]
    """<p>A pre-signed URL to temporarily download the full message content.</p>"""
    metadata: NotRequired["capo_mailmanager.types.metadata.Metadata"]
    """<p>The metadata about the email.</p>"""
    envelope: NotRequired["capo_mailmanager.types.envelope.Envelope"]
    """<p>The SMTP envelope information of the email.</p>"""
    thread: NotRequired[
        "capo_mailmanager.types.archive_message_thread.ArchiveMessageThread"
    ]
    """<p>The conversation of the message in this archive. This member is absent when the message has no conversation.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetArchiveMessageResponse) -> dict:
    out: dict = {}
    if "message_download_link" in value:
        out["MessageDownloadLink"] = value["message_download_link"]
    if "metadata" in value:
        import capo_mailmanager.types.metadata

        out["Metadata"] = capo_mailmanager.types.metadata.serialize_aws_json_1_0(
            value["metadata"]
        )
    if "envelope" in value:
        import capo_mailmanager.types.envelope

        out["Envelope"] = capo_mailmanager.types.envelope.serialize_aws_json_1_0(
            value["envelope"]
        )
    if "thread" in value:
        import capo_mailmanager.types.archive_message_thread

        out["Thread"] = (
            capo_mailmanager.types.archive_message_thread.serialize_aws_json_1_0(
                value["thread"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetArchiveMessageResponse:
    out: GetArchiveMessageResponse = {}  # type: ignore[typeddict-item]
    if data.get("MessageDownloadLink") is not None:
        out["message_download_link"] = data["MessageDownloadLink"]
    if data.get("Metadata") is not None:
        import capo_mailmanager.types.metadata

        out["metadata"] = capo_mailmanager.types.metadata.deserialize_aws_json_1_0(
            data["Metadata"]
        )
    if data.get("Envelope") is not None:
        import capo_mailmanager.types.envelope

        out["envelope"] = capo_mailmanager.types.envelope.deserialize_aws_json_1_0(
            data["Envelope"]
        )
    if data.get("Thread") is not None:
        import capo_mailmanager.types.archive_message_thread

        out["thread"] = (
            capo_mailmanager.types.archive_message_thread.deserialize_aws_json_1_0(
                data["Thread"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetArchiveMessageResponse) -> dict:
    out: dict = {}
    if "message_download_link" in value:
        out["MessageDownloadLink"] = value["message_download_link"]
    if "metadata" in value:
        import capo_mailmanager.types.metadata

        out["Metadata"] = capo_mailmanager.types.metadata.serialize_cbor(
            value["metadata"]
        )
    if "envelope" in value:
        import capo_mailmanager.types.envelope

        out["Envelope"] = capo_mailmanager.types.envelope.serialize_cbor(
            value["envelope"]
        )
    if "thread" in value:
        import capo_mailmanager.types.archive_message_thread

        out["Thread"] = capo_mailmanager.types.archive_message_thread.serialize_cbor(
            value["thread"]
        )
    return out


def deserialize_cbor(data: dict) -> GetArchiveMessageResponse:
    out: GetArchiveMessageResponse = {}  # type: ignore[typeddict-item]
    if data.get("MessageDownloadLink") is not None:
        out["message_download_link"] = data["MessageDownloadLink"]
    if data.get("Metadata") is not None:
        import capo_mailmanager.types.metadata

        out["metadata"] = capo_mailmanager.types.metadata.deserialize_cbor(
            data["Metadata"]
        )
    if data.get("Envelope") is not None:
        import capo_mailmanager.types.envelope

        out["envelope"] = capo_mailmanager.types.envelope.deserialize_cbor(
            data["Envelope"]
        )
    if data.get("Thread") is not None:
        import capo_mailmanager.types.archive_message_thread

        out["thread"] = capo_mailmanager.types.archive_message_thread.deserialize_cbor(
            data["Thread"]
        )
    return out


def redact_sensitive(value: GetArchiveMessageResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata" in value:
        import capo_mailmanager.types.metadata

        out["metadata"] = capo_mailmanager.types.metadata.redact_sensitive(
            value["metadata"]
        )
    return out
