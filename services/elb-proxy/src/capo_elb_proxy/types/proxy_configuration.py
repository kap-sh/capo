"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.configuration_archive
    import capo_elb_proxy.types.configuration_file


class ProxyConfiguration(TypedDict, closed=True):
    configuration_file: NotRequired[
        "capo_elb_proxy.types.configuration_file.ConfigurationFile"
    ]
    """The configuration file for the proxy."""
    configuration_archive: NotRequired[
        "capo_elb_proxy.types.configuration_archive.ConfigurationArchive"
    ]
    """The configuration archive for the proxy. This is a bundle of the files referenced by the configuration file."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProxyConfiguration) -> dict:
    out: dict = {}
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
    return out


def _redact_sensitive(value: ProxyConfiguration) -> dict[str, Any]:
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
