"""Generated from Smithy shape ``com.amazonaws.datazone#MetadataFormsSummary``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.metadata_form_summary

MetadataFormsSummary: TypeAlias = list[
    "capo_datazone.types.metadata_form_summary.MetadataFormSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetadataFormsSummary:
    import capo_datazone.types.metadata_form_summary

    out: MetadataFormsSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.metadata_form_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: MetadataFormsSummary) -> list[Any]:
    import capo_datazone.types.metadata_form_summary

    return [
        capo_datazone.types.metadata_form_summary._redact_sensitive(item)
        for item in value
    ]
