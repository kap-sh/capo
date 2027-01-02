"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketEncryptionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.server_side_encryption_configuration


class GetBucketEncryptionOutput(TypedDict, closed=True):
    server_side_encryption_configuration: NotRequired[
        "capo_s3.types.server_side_encryption_configuration.ServerSideEncryptionConfiguration"
    ]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketEncryptionOutput:
    out: GetBucketEncryptionOutput = {}  # type: ignore[typeddict-item]
    child_server_side_encryption_configuration = el.find(
        "ServerSideEncryptionConfiguration"
    )
    if child_server_side_encryption_configuration is not None:
        import capo_s3.types.server_side_encryption_configuration

        out["server_side_encryption_configuration"] = (
            capo_s3.types.server_side_encryption_configuration._deserialize_xml(
                child_server_side_encryption_configuration
            )
        )
    return out


def _redact_sensitive(value: GetBucketEncryptionOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "server_side_encryption_configuration" in value:
        import capo_s3.types.server_side_encryption_configuration

        out["server_side_encryption_configuration"] = (
            capo_s3.types.server_side_encryption_configuration._redact_sensitive(
                value["server_side_encryption_configuration"]
            )
        )
    return out
