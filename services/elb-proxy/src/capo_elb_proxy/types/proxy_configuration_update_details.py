"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyConfigurationUpdateDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.configuration_metadata


class ProxyConfigurationUpdateDetails(TypedDict, closed=True):
    new_configuration_metadata: NotRequired[
        "capo_elb_proxy.types.configuration_metadata.ConfigurationMetadata"
    ]
    """The configuration metadata for the configuration that was submitted with this update."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyConfigurationUpdateDetails) -> dict:
    out: dict = {}
    if "new_configuration_metadata" in value:
        import capo_elb_proxy.types.configuration_metadata

        out["newConfigurationMetadata"] = (
            capo_elb_proxy.types.configuration_metadata.serialize_cbor(
                value["new_configuration_metadata"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> ProxyConfigurationUpdateDetails:
    out: ProxyConfigurationUpdateDetails = {}  # type: ignore[typeddict-item]
    if data.get("newConfigurationMetadata") is not None:
        import capo_elb_proxy.types.configuration_metadata

        out["new_configuration_metadata"] = (
            capo_elb_proxy.types.configuration_metadata.deserialize_cbor(
                data["newConfigurationMetadata"]
            )
        )
    return out
