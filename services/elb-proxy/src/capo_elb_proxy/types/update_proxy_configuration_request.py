"""Generated from Smithy shape ``com.amazonaws.elbproxy#UpdateProxyConfigurationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.configuration_archive
    import capo_elb_proxy.types.configuration_file
    import capo_elb_proxy.types.customer_kms_key_arn
    import capo_elb_proxy.types.proxy_identifier


class UpdateProxyConfigurationRequest(TypedDict, closed=True):
    proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier"
    """The Amazon Resource Name (ARN) of the proxy."""
    configuration_file: NotRequired[
        "capo_elb_proxy.types.configuration_file.ConfigurationFile"
    ]
    """The updated configuration file for the proxy. If you don't specify a value, the existing configuration file is unchanged."""
    configuration_archive: NotRequired[
        "capo_elb_proxy.types.configuration_archive.ConfigurationArchive"
    ]
    """The updated configuration archive for the proxy. If you don't specify a value, the existing configuration archive is unchanged."""
    reset_configuration_archive: NotRequired["bool"]
    """Indicates whether to remove the configuration archive from the proxy."""
    customer_kms_key_arn: NotRequired[
        "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
    ]
    """The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. Specify a new ARN to set or rotate the key. If you don't specify a value, the existing key is unchanged."""
    reset_customer_kms_key_arn: NotRequired["bool"]
    """Indicates whether to remove the customer managed KMS key from the proxy and use the default service-owned key."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateProxyConfigurationRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    if "configuration_file" in value:
        import capo_elb_proxy.types.configuration_file

        out["configurationFile"] = (
            capo_elb_proxy.types.configuration_file._serialize_cbor(
                value["configuration_file"]
            )
        )
    if "configuration_archive" in value:
        import capo_elb_proxy.types.configuration_archive

        out["configurationArchive"] = (
            capo_elb_proxy.types.configuration_archive._serialize_cbor(
                value["configuration_archive"]
            )
        )
    if "reset_configuration_archive" in value:
        out["resetConfigurationArchive"] = value["reset_configuration_archive"]
    if "customer_kms_key_arn" in value:
        out["customerKmsKeyArn"] = value["customer_kms_key_arn"]
    if "reset_customer_kms_key_arn" in value:
        out["resetCustomerKmsKeyArn"] = value["reset_customer_kms_key_arn"]
    return out


def _redact_sensitive(value: UpdateProxyConfigurationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "configuration_file" in value:
        import capo_elb_proxy.types.configuration_file

        out["configuration_file"] = (
            capo_elb_proxy.types.configuration_file._redact_sensitive(
                value["configuration_file"]
            )
        )
    if "configuration_archive" in value:
        import capo_elb_proxy.types.configuration_archive

        out["configuration_archive"] = (
            capo_elb_proxy.types.configuration_archive._redact_sensitive(
                value["configuration_archive"]
            )
        )
    return out
