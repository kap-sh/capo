"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ScteInManifests``."""

from typing import Literal, TypeAlias, cast

ScteInManifests: TypeAlias = Literal[
    "ALL",
    "MATCHES_FILTER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ScteInManifests) -> str:
    return value


def _deserialize_json(data: str) -> ScteInManifests:
    return cast(ScteInManifests, data)
