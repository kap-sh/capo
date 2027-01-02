"""Generated from Smithy shape ``com.amazonaws.mailmanager#SavedAddresses``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.saved_address

SavedAddresses: TypeAlias = list["capo_mailmanager.types.saved_address.SavedAddress"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SavedAddresses:
    import capo_mailmanager.types.saved_address

    out: SavedAddresses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.saved_address._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SavedAddresses:
    import capo_mailmanager.types.saved_address

    out: SavedAddresses = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.saved_address._deserialize_cbor(item))
    return out


def _redact_sensitive(value: SavedAddresses) -> list[Any]:
    import capo_mailmanager.types.saved_address

    return [
        capo_mailmanager.types.saved_address._redact_sensitive(item) for item in value
    ]
