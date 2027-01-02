"""Generated from Smithy shape ``com.amazonaws.context#AccessControlList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.access_control_entry

AccessControlList: TypeAlias = list[
    "capo_context.types.access_control_entry.AccessControlEntry"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AccessControlList) -> list:
    import capo_context.types.access_control_entry

    out: list = []
    for item in value:
        out.append(capo_context.types.access_control_entry._serialize_cbor(item))
    return out


def _redact_sensitive(value: AccessControlList) -> list[Any]:
    import capo_context.types.access_control_entry

    return [
        capo_context.types.access_control_entry._redact_sensitive(item)
        for item in value
    ]
