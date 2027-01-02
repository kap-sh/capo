"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#RedundantIngestCredentials``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ivs_realtime.types.redundant_ingest_credential

RedundantIngestCredentials: TypeAlias = list[
    "capo_ivs_realtime.types.redundant_ingest_credential.RedundantIngestCredential"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RedundantIngestCredentials:
    import capo_ivs_realtime.types.redundant_ingest_credential

    out: RedundantIngestCredentials = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ivs_realtime.types.redundant_ingest_credential._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RedundantIngestCredentials) -> list[Any]:
    import capo_ivs_realtime.types.redundant_ingest_credential

    return [
        capo_ivs_realtime.types.redundant_ingest_credential._redact_sensitive(item)
        for item in value
    ]
