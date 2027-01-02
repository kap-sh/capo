"""Generated from Smithy shape ``com.amazonaws.connect#MediaConcurrencies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.media_concurrency

MediaConcurrencies: TypeAlias = list[
    "capo_connect.types.media_concurrency.MediaConcurrency"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MediaConcurrencies) -> list:
    import capo_connect.types.media_concurrency

    out: list = []
    for item in value:
        out.append(capo_connect.types.media_concurrency._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MediaConcurrencies:
    import capo_connect.types.media_concurrency

    out: MediaConcurrencies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.media_concurrency._deserialize_json(item))
    return out
