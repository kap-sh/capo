"""Generated from Smithy shape ``com.amazonaws.drs#StartSourceNetworkRecoveryRequestNetworkEntries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.start_source_network_recovery_request_network_entry

StartSourceNetworkRecoveryRequestNetworkEntries: TypeAlias = list[
    "capo_drs.types.start_source_network_recovery_request_network_entry.StartSourceNetworkRecoveryRequestNetworkEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StartSourceNetworkRecoveryRequestNetworkEntries) -> list:
    import capo_drs.types.start_source_network_recovery_request_network_entry

    out: list = []
    for item in value:
        out.append(
            capo_drs.types.start_source_network_recovery_request_network_entry._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(
    value: StartSourceNetworkRecoveryRequestNetworkEntries,
) -> list[Any]:
    import capo_drs.types.start_source_network_recovery_request_network_entry

    return [
        capo_drs.types.start_source_network_recovery_request_network_entry._redact_sensitive(
            item
        )
        for item in value
    ]
