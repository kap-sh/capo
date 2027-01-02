"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#HitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.hit

HitList: TypeAlias = list["capo_cloudsearch_domain.types.hit.Hit"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HitList:
    import capo_cloudsearch_domain.types.hit

    out: HitList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudsearch_domain.types.hit._deserialize_json(item))
    return out
