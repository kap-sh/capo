"""Generated from Smithy shape ``com.amazonaws.elbproxy#ConfigurationFile``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.configuration_file_bytes


class ConfigurationFile(TypedDict, closed=True):
    configuration_bytes: (
        "capo_elb_proxy.types.configuration_file_bytes.ConfigurationFileBytes"
    )
    """The contents of the configuration file."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConfigurationFile) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.configuration_file_bytes

    out["configurationBytes"] = (
        capo_elb_proxy.types.configuration_file_bytes.serialize_cbor(
            value["configuration_bytes"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> ConfigurationFile:
    out: ConfigurationFile = {}  # type: ignore[typeddict-item]
    if data.get("configurationBytes") is not None:
        import capo_elb_proxy.types.configuration_file_bytes

        out["configuration_bytes"] = (
            capo_elb_proxy.types.configuration_file_bytes.deserialize_cbor(
                data["configurationBytes"]
            )
        )
    else:
        out["configuration_bytes"] = b""
    return out


def redact_sensitive(value: ConfigurationFile) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "configuration_bytes" in value:
        out["configuration_bytes"] = "*** Sensitive Data Redacted ***"
    return out
