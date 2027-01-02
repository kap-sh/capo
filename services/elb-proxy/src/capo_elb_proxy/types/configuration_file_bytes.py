"""Generated from Smithy shape ``com.amazonaws.elbproxy#ConfigurationFileBytes``."""

from typing import TypeAlias

"""The contents of the configuration file."""
ConfigurationFileBytes: TypeAlias = bytes


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConfigurationFileBytes) -> ConfigurationFileBytes:
    return value


def _deserialize_cbor(data: ConfigurationFileBytes) -> ConfigurationFileBytes:
    return data
