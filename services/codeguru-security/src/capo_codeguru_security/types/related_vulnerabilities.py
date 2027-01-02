"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#RelatedVulnerabilities``."""

from typing import TypeAlias

RelatedVulnerabilities: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RelatedVulnerabilities:
    return [item for item in data if item is not None]
