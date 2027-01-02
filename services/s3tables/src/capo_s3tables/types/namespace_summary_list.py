"""Generated from Smithy shape ``com.amazonaws.s3tables#NamespaceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.namespace_summary

NamespaceSummaryList: TypeAlias = list[
    "capo_s3tables.types.namespace_summary.NamespaceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NamespaceSummaryList:
    import capo_s3tables.types.namespace_summary

    out: NamespaceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3tables.types.namespace_summary._deserialize_json(item))
    return out
