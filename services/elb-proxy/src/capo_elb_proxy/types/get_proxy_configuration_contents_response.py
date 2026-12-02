"""Generated from Smithy shape ``com.amazonaws.elbproxy#GetProxyConfigurationContentsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.configuration_archive_bytes
    import capo_elb_proxy.types.configuration_file_bytes
    import capo_elb_proxy.types.configuration_metadata
    import capo_elb_proxy.types.customer_kms_key_arn


class GetProxyConfigurationContentsResponse(TypedDict, closed=True):
    configuration_file_contents: NotRequired[
        "capo_elb_proxy.types.configuration_file_bytes.ConfigurationFileBytes"
    ]
    """The configuration file contents. Populated only if `includeConfigFile` was `true`."""
    configuration_archive_contents: NotRequired[
        "capo_elb_proxy.types.configuration_archive_bytes.ConfigurationArchiveBytes"
    ]
    """The configuration archive contents. Populated only if `includeConfigArchive` was `true`."""
    configuration_metadata: NotRequired[
        "capo_elb_proxy.types.configuration_metadata.ConfigurationMetadata"
    ]
    """The configuration metadata for the proxy."""
    customer_kms_key_arn: NotRequired[
        "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
    ]
    """CMK ARN used to encrypt the proxy's configuration content"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetProxyConfigurationContentsResponse) -> dict:
    out: dict = {}
    if "configuration_file_contents" in value:
        import capo_elb_proxy.types.configuration_file_bytes

        out["configurationFileContents"] = (
            capo_elb_proxy.types.configuration_file_bytes.serialize_cbor(
                value["configuration_file_contents"]
            )
        )
    if "configuration_archive_contents" in value:
        import capo_elb_proxy.types.configuration_archive_bytes

        out["configurationArchiveContents"] = (
            capo_elb_proxy.types.configuration_archive_bytes.serialize_cbor(
                value["configuration_archive_contents"]
            )
        )
    if "configuration_metadata" in value:
        import capo_elb_proxy.types.configuration_metadata

        out["configurationMetadata"] = (
            capo_elb_proxy.types.configuration_metadata.serialize_cbor(
                value["configuration_metadata"]
            )
        )
    if "customer_kms_key_arn" in value:
        out["customerKmsKeyArn"] = value["customer_kms_key_arn"]
    return out


def deserialize_cbor(data: dict) -> GetProxyConfigurationContentsResponse:
    out: GetProxyConfigurationContentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("configurationFileContents") is not None:
        import capo_elb_proxy.types.configuration_file_bytes

        out["configuration_file_contents"] = (
            capo_elb_proxy.types.configuration_file_bytes.deserialize_cbor(
                data["configurationFileContents"]
            )
        )
    if data.get("configurationArchiveContents") is not None:
        import capo_elb_proxy.types.configuration_archive_bytes

        out["configuration_archive_contents"] = (
            capo_elb_proxy.types.configuration_archive_bytes.deserialize_cbor(
                data["configurationArchiveContents"]
            )
        )
    if data.get("configurationMetadata") is not None:
        import capo_elb_proxy.types.configuration_metadata

        out["configuration_metadata"] = (
            capo_elb_proxy.types.configuration_metadata.deserialize_cbor(
                data["configurationMetadata"]
            )
        )
    if data.get("customerKmsKeyArn") is not None:
        out["customer_kms_key_arn"] = data["customerKmsKeyArn"]
    return out


def redact_sensitive(value: GetProxyConfigurationContentsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "configuration_file_contents" in value:
        out["configuration_file_contents"] = "*** Sensitive Data Redacted ***"
    if "configuration_archive_contents" in value:
        out["configuration_archive_contents"] = "*** Sensitive Data Redacted ***"
    return out
