"""Generated from Smithy shape ``com.amazonaws.elbproxy#ConfigurationArchiveBytes``."""

from typing import TypeAlias

"""The contents of the configuration archive."""
ConfigurationArchiveBytes: TypeAlias = bytes


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConfigurationArchiveBytes) -> ConfigurationArchiveBytes:
    return value


def deserialize_cbor(data: ConfigurationArchiveBytes) -> ConfigurationArchiveBytes:
    return data
