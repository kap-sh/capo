"""Generated from Smithy shape ``com.amazonaws.continuum#AdvisoryUrlList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.advisory_url

AdvisoryUrlList: TypeAlias = list["capo_continuum.types.advisory_url.AdvisoryUrl"]


# --- restJson1 ser/de ---
def serialize_json(value: AdvisoryUrlList) -> list:
    return list(value)


def deserialize_json(data: list) -> AdvisoryUrlList:
    return [item for item in data if item is not None]
