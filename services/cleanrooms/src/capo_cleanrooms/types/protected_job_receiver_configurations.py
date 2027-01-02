"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJobReceiverConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.protected_job_receiver_configuration

ProtectedJobReceiverConfigurations: TypeAlias = list[
    "capo_cleanrooms.types.protected_job_receiver_configuration.ProtectedJobReceiverConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProtectedJobReceiverConfigurations:
    import capo_cleanrooms.types.protected_job_receiver_configuration

    out: ProtectedJobReceiverConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.protected_job_receiver_configuration._deserialize_json(
                item
            )
        )
    return out
