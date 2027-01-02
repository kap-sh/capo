"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#DocumentServiceWarnings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.document_service_warning

DocumentServiceWarnings: TypeAlias = list[
    "capo_cloudsearch_domain.types.document_service_warning.DocumentServiceWarning"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DocumentServiceWarnings:
    import capo_cloudsearch_domain.types.document_service_warning

    out: DocumentServiceWarnings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudsearch_domain.types.document_service_warning._deserialize_json(
                item
            )
        )
    return out
