"""Generated from Smithy shape ``com.amazonaws.elbproxy#UpdateProxyNetworkConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_elb_proxy.types.amazon_resource_name
    import capo_elb_proxy.types.configuration_metadata
    import capo_elb_proxy.types.customer_kms_key_arn
    import capo_elb_proxy.types.iam_role_arn
    import capo_elb_proxy.types.proxy_name
    import capo_elb_proxy.types.proxy_network_configuration
    import capo_elb_proxy.types.proxy_status
    import capo_elb_proxy.types.proxy_type
    import capo_elb_proxy.types.proxy_version


class UpdateProxyNetworkConfigurationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_elb_proxy.types.amazon_resource_name.AmazonResourceName"]
    """The Amazon Resource Name (ARN) of the proxy."""
    name: NotRequired["capo_elb_proxy.types.proxy_name.ProxyName"]
    """The name of the proxy."""
    type: NotRequired["capo_elb_proxy.types.proxy_type.ProxyType"]
    """The type of proxy."""
    proxy_version: NotRequired["capo_elb_proxy.types.proxy_version.ProxyVersion"]
    """The version of the proxy software."""
    dns_name: NotRequired["str"]
    """The DNS name of the proxy."""
    role_arn: NotRequired["capo_elb_proxy.types.iam_role_arn.IamRoleArn"]
    """The Amazon Resource Name (ARN) of the IAM role that provides permissions to the code that your Envoy configuration runs on the proxy, such as filters and extensions. These are the permissions that this code needs when it calls AWS services."""
    network_configuration: NotRequired[
        "capo_elb_proxy.types.proxy_network_configuration.ProxyNetworkConfiguration"
    ]
    """The network configuration for the proxy."""
    status: NotRequired["capo_elb_proxy.types.proxy_status.ProxyStatus"]
    """The status of the proxy."""
    configuration_metadata: NotRequired[
        "capo_elb_proxy.types.configuration_metadata.ConfigurationMetadata"
    ]
    """The configuration metadata for the proxy."""
    created_at: NotRequired["datetime.datetime"]
    """The date and time that the proxy was created."""
    customer_kms_key_arn: NotRequired[
        "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
    ]
    """The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. This value is absent when the proxy uses the default service-owned key."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateProxyNetworkConfigurationResponse) -> dict:
    out: dict = {}
    if "arn" in value:
        out["arn"] = value["arn"]
    if "name" in value:
        out["name"] = value["name"]
    if "type" in value:
        import capo_elb_proxy.types.proxy_type

        out["type"] = capo_elb_proxy.types.proxy_type.serialize_cbor(value["type"])
    if "proxy_version" in value:
        out["proxyVersion"] = value["proxy_version"]
    if "dns_name" in value:
        out["dnsName"] = value["dns_name"]
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    if "network_configuration" in value:
        import capo_elb_proxy.types.proxy_network_configuration

        out["networkConfiguration"] = (
            capo_elb_proxy.types.proxy_network_configuration.serialize_cbor(
                value["network_configuration"]
            )
        )
    if "status" in value:
        import capo_elb_proxy.types.proxy_status

        out["status"] = capo_elb_proxy.types.proxy_status.serialize_cbor(
            value["status"]
        )
    if "configuration_metadata" in value:
        import capo_elb_proxy.types.configuration_metadata

        out["configurationMetadata"] = (
            capo_elb_proxy.types.configuration_metadata.serialize_cbor(
                value["configuration_metadata"]
            )
        )
    if "created_at" in value:
        import capo_elb_proxy.types._prelude.timestamp

        out["createdAt"] = capo_elb_proxy.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    if "customer_kms_key_arn" in value:
        out["customerKmsKeyArn"] = value["customer_kms_key_arn"]
    return out


def deserialize_cbor(data: dict) -> UpdateProxyNetworkConfigurationResponse:
    out: UpdateProxyNetworkConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        import capo_elb_proxy.types.proxy_type

        out["type"] = capo_elb_proxy.types.proxy_type.deserialize_cbor(data["type"])
    if data.get("proxyVersion") is not None:
        out["proxy_version"] = data["proxyVersion"]
    if data.get("dnsName") is not None:
        out["dns_name"] = data["dnsName"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("networkConfiguration") is not None:
        import capo_elb_proxy.types.proxy_network_configuration

        out["network_configuration"] = (
            capo_elb_proxy.types.proxy_network_configuration.deserialize_cbor(
                data["networkConfiguration"]
            )
        )
    if data.get("status") is not None:
        import capo_elb_proxy.types.proxy_status

        out["status"] = capo_elb_proxy.types.proxy_status.deserialize_cbor(
            data["status"]
        )
    if data.get("configurationMetadata") is not None:
        import capo_elb_proxy.types.configuration_metadata

        out["configuration_metadata"] = (
            capo_elb_proxy.types.configuration_metadata.deserialize_cbor(
                data["configurationMetadata"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["created_at"] = capo_elb_proxy.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    if data.get("customerKmsKeyArn") is not None:
        out["customer_kms_key_arn"] = data["customerKmsKeyArn"]
    return out
