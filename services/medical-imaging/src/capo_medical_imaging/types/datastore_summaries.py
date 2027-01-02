"""Generated from Smithy shape ``com.amazonaws.medicalimaging#DatastoreSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medical_imaging.types.datastore_summary

DatastoreSummaries: TypeAlias = list[
    "capo_medical_imaging.types.datastore_summary.DatastoreSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatastoreSummaries:
    import capo_medical_imaging.types.datastore_summary

    out: DatastoreSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medical_imaging.types.datastore_summary._deserialize_json(item))
    return out
