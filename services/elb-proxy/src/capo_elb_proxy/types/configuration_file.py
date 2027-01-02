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
def _serialize_cbor(value: ConfigurationFile) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.configuration_file_bytes

    out["configurationBytes"] = (
        capo_elb_proxy.types.configuration_file_bytes._serialize_cbor(
            value["configuration_bytes"]
        )
    )
    return out


def _redact_sensitive(value: ConfigurationFile) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "configuration_bytes" in value:
        out["configuration_bytes"] = "*** Sensitive Data Redacted ***"
    return out
