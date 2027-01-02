"""Generated from Smithy shape ``com.amazonaws.ivs#BatchStartViewerSessionRevocationErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.batch_start_viewer_session_revocation_error

BatchStartViewerSessionRevocationErrors: TypeAlias = list[
    "capo_ivs.types.batch_start_viewer_session_revocation_error.BatchStartViewerSessionRevocationError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchStartViewerSessionRevocationErrors:
    import capo_ivs.types.batch_start_viewer_session_revocation_error

    out: BatchStartViewerSessionRevocationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ivs.types.batch_start_viewer_session_revocation_error._deserialize_json(
                item
            )
        )
    return out
