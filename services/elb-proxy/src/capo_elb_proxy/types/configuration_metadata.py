"""Generated from Smithy shape ``com.amazonaws.elbproxy#ConfigurationMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class ConfigurationMetadata(TypedDict, closed=True):
    config_file_hash: NotRequired["str"]
    """The SHA-256 hash of the configuration file."""
    config_archive_hash: NotRequired["str"]
    """The SHA-256 hash of the configuration archive. This value is absent when the proxy does not have a configuration archive."""
    config_file_last_updated_at: NotRequired["datetime.datetime"]
    """The date and time that the configuration file was last updated."""
    config_archive_last_updated_at: NotRequired["datetime.datetime"]
    """The date and time that the configuration archive was last updated."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConfigurationMetadata) -> dict:
    out: dict = {}
    if "config_file_hash" in value:
        out["configFileHash"] = value["config_file_hash"]
    if "config_archive_hash" in value:
        out["configArchiveHash"] = value["config_archive_hash"]
    if "config_file_last_updated_at" in value:
        import capo_elb_proxy.types._prelude.timestamp

        out["configFileLastUpdatedAt"] = (
            capo_elb_proxy.types._prelude.timestamp.serialize_cbor(
                value["config_file_last_updated_at"]
            )
        )
    if "config_archive_last_updated_at" in value:
        import capo_elb_proxy.types._prelude.timestamp

        out["configArchiveLastUpdatedAt"] = (
            capo_elb_proxy.types._prelude.timestamp.serialize_cbor(
                value["config_archive_last_updated_at"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> ConfigurationMetadata:
    out: ConfigurationMetadata = {}  # type: ignore[typeddict-item]
    if data.get("configFileHash") is not None:
        out["config_file_hash"] = data["configFileHash"]
    if data.get("configArchiveHash") is not None:
        out["config_archive_hash"] = data["configArchiveHash"]
    if data.get("configFileLastUpdatedAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["config_file_last_updated_at"] = (
            capo_elb_proxy.types._prelude.timestamp.deserialize_cbor(
                data["configFileLastUpdatedAt"]
            )
        )
    if data.get("configArchiveLastUpdatedAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["config_archive_last_updated_at"] = (
            capo_elb_proxy.types._prelude.timestamp.deserialize_cbor(
                data["configArchiveLastUpdatedAt"]
            )
        )
    return out
