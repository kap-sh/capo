"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#Stats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.field_stats
    import capo_cloudsearch_domain.types.string

Stats: TypeAlias = dict[
    "capo_cloudsearch_domain.types.string.String",
    "capo_cloudsearch_domain.types.field_stats.FieldStats",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Stats:
    out: Stats = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_cloudsearch_domain.types.field_stats

        out[key] = capo_cloudsearch_domain.types.field_stats._deserialize_json(value)
    return out
