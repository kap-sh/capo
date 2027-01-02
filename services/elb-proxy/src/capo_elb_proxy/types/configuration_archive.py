"""Generated from Smithy shape ``com.amazonaws.elbproxy#ConfigurationArchive``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.configuration_archive_bytes


class ConfigurationArchive(TypedDict, closed=True):
    configuration_bytes: (
        "capo_elb_proxy.types.configuration_archive_bytes.ConfigurationArchiveBytes"
    )
    """The contents of the configuration archive."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConfigurationArchive) -> dict:
    out: dict = {}
    import capo_elb_proxy.types.configuration_archive_bytes

    out["configurationBytes"] = (
        capo_elb_proxy.types.configuration_archive_bytes._serialize_cbor(
            value["configuration_bytes"]
        )
    )
    return out


def _redact_sensitive(value: ConfigurationArchive) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "configuration_bytes" in value:
        out["configuration_bytes"] = "*** Sensitive Data Redacted ***"
    return out
