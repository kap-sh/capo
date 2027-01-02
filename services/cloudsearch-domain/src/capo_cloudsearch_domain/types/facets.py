"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#Facets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.bucket_info
    import capo_cloudsearch_domain.types.string

Facets: TypeAlias = dict[
    "capo_cloudsearch_domain.types.string.String",
    "capo_cloudsearch_domain.types.bucket_info.BucketInfo",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Facets:
    out: Facets = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_cloudsearch_domain.types.bucket_info

        out[key] = capo_cloudsearch_domain.types.bucket_info._deserialize_json(value)
    return out
