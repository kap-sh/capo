"""Generated from Smithy shape ``com.amazonaws.elbproxy#UpdateProxyConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elb_proxy.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elb_proxy.types.configuration_metadata
    import capo_elb_proxy.types.customer_kms_key_arn
    import capo_elb_proxy.types.proxy_update_identifier


class UpdateProxyConfigurationResponse(TypedDict, closed=True):
    configuration_metadata: (
        "capo_elb_proxy.types.configuration_metadata.ConfigurationMetadata"
    )
    """The configuration metadata for the proxy after the update."""
    update_id: NotRequired[
        "capo_elb_proxy.types.proxy_update_identifier.ProxyUpdateIdentifier"
    ]
    """The ID of the update that was submitted."""
    customer_kms_key_arn: NotRequired[
        "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
    ]
    """The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content after the update. This value is absent when the proxy uses the default service-owned key."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateProxyConfigurationResponse) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.configuration_metadata

    out["configurationMetadata"] = (
        capo_elb_proxy.types.configuration_metadata.serialize_cbor(
            value["configuration_metadata"]
        )
    )
    if "update_id" in value:
        out["updateId"] = value["update_id"]
    if "customer_kms_key_arn" in value:
        out["customerKmsKeyArn"] = value["customer_kms_key_arn"]
    return out


def deserialize_cbor(data: dict) -> UpdateProxyConfigurationResponse:
    out: UpdateProxyConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("configurationMetadata") is not None:
        import capo_elb_proxy.types.configuration_metadata

        out["configuration_metadata"] = (
            capo_elb_proxy.types.configuration_metadata.deserialize_cbor(
                data["configurationMetadata"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateProxyConfigurationResponse.configuration_metadata required"
        )
    if data.get("updateId") is not None:
        out["update_id"] = data["updateId"]
    if data.get("customerKmsKeyArn") is not None:
        out["customer_kms_key_arn"] = data["customerKmsKeyArn"]
    return out
