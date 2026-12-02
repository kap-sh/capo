"""Generated from Smithy shape ``com.amazonaws.elbproxy#CreateProxyRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_elb_proxy.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elb_proxy.types.client_token
    import capo_elb_proxy.types.customer_kms_key_arn
    import capo_elb_proxy.types.iam_role_arn
    import capo_elb_proxy.types.proxy_attribute_list
    import capo_elb_proxy.types.proxy_configuration
    import capo_elb_proxy.types.proxy_name
    import capo_elb_proxy.types.proxy_network_user_configuration
    import capo_elb_proxy.types.proxy_type
    import capo_elb_proxy.types.proxy_version
    import capo_elb_proxy.types.tag_map


class CreateProxyRequest(TypedDict, closed=True):
    name: "capo_elb_proxy.types.proxy_name.ProxyName"
    """The name of the proxy. The name must be unique within your account for the Region. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character."""
    type: "capo_elb_proxy.types.proxy_type.ProxyType"
    """The type of proxy."""
    proxy_version: "capo_elb_proxy.types.proxy_version.ProxyVersion"
    """The version of the proxy software, in `major.minor` format."""
    role_arn: "capo_elb_proxy.types.iam_role_arn.IamRoleArn"
    """The Amazon Resource Name (ARN) of the IAM role that provides permissions to the code that your Envoy configuration runs on the proxy, such as filters and extensions. These are the permissions that this code needs when it calls AWS services."""
    configuration: "capo_elb_proxy.types.proxy_configuration.ProxyConfiguration"
    """The configuration for the proxy."""
    network_configuration: "capo_elb_proxy.types.proxy_network_user_configuration.ProxyNetworkUserConfiguration"
    """The network configuration for the proxy."""
    attributes: NotRequired[
        "capo_elb_proxy.types.proxy_attribute_list.ProxyAttributeList"
    ]
    """The attributes for the proxy. Attributes can be changed after creation. Attributes that you don't specify are set to their default values."""
    customer_kms_key_arn: NotRequired[
        "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
    ]
    """The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. If you don't specify a key, the default service-owned key is used."""
    tags: NotRequired["capo_elb_proxy.types.tag_map.TagMap"]
    """The tags for the proxy."""
    client_token: NotRequired["capo_elb_proxy.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateProxyRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_elb_proxy.types.proxy_type

    out["type"] = capo_elb_proxy.types.proxy_type.serialize_cbor(value["type"])
    out["proxyVersion"] = value["proxy_version"]
    out["roleArn"] = value["role_arn"]
    import capo_elb_proxy.types.proxy_configuration

    out["configuration"] = capo_elb_proxy.types.proxy_configuration.serialize_cbor(
        value["configuration"]
    )
    import capo_elb_proxy.types.proxy_network_user_configuration

    out["networkConfiguration"] = (
        capo_elb_proxy.types.proxy_network_user_configuration.serialize_cbor(
            value["network_configuration"]
        )
    )
    if "attributes" in value:
        import capo_elb_proxy.types.proxy_attribute_list

        out["attributes"] = capo_elb_proxy.types.proxy_attribute_list.serialize_cbor(
            value["attributes"]
        )
    if "customer_kms_key_arn" in value:
        out["customerKmsKeyArn"] = value["customer_kms_key_arn"]
    if "tags" in value:
        import capo_elb_proxy.types.tag_map

        out["tags"] = capo_elb_proxy.types.tag_map.serialize_cbor(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_cbor(data: dict) -> CreateProxyRequest:
    out: CreateProxyRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("type") is not None:
        import capo_elb_proxy.types.proxy_type

        out["type"] = capo_elb_proxy.types.proxy_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_elb_proxy.types.proxy_type.ProxyType", "")
    if data.get("proxyVersion") is not None:
        out["proxy_version"] = data["proxyVersion"]
    else:
        out["proxy_version"] = ""
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    else:
        out["role_arn"] = ""
    if data.get("configuration") is not None:
        import capo_elb_proxy.types.proxy_configuration

        out["configuration"] = (
            capo_elb_proxy.types.proxy_configuration.deserialize_cbor(
                data["configuration"]
            )
        )
    else:
        raise DeserializationError("CreateProxyRequest.configuration required")
    if data.get("networkConfiguration") is not None:
        import capo_elb_proxy.types.proxy_network_user_configuration

        out["network_configuration"] = (
            capo_elb_proxy.types.proxy_network_user_configuration.deserialize_cbor(
                data["networkConfiguration"]
            )
        )
    else:
        raise DeserializationError("CreateProxyRequest.network_configuration required")
    if data.get("attributes") is not None:
        import capo_elb_proxy.types.proxy_attribute_list

        out["attributes"] = capo_elb_proxy.types.proxy_attribute_list.deserialize_cbor(
            data["attributes"]
        )
    if data.get("customerKmsKeyArn") is not None:
        out["customer_kms_key_arn"] = data["customerKmsKeyArn"]
    if data.get("tags") is not None:
        import capo_elb_proxy.types.tag_map

        out["tags"] = capo_elb_proxy.types.tag_map.deserialize_cbor(data["tags"])
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out


def redact_sensitive(value: CreateProxyRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "configuration" in value:
        import capo_elb_proxy.types.proxy_configuration

        out["configuration"] = (
            capo_elb_proxy.types.proxy_configuration.redact_sensitive(
                value["configuration"]
            )
        )
    return out
