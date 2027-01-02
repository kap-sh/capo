"""Generated from Smithy shape ``com.amazonaws.invoicing#SupplementalDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.supplemental_document

SupplementalDocuments: TypeAlias = list[
    "capo_invoicing.types.supplemental_document.SupplementalDocument"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SupplementalDocuments:
    import capo_invoicing.types.supplemental_document

    out: SupplementalDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_invoicing.types.supplemental_document._deserialize_aws_json_1_0(item)
        )
    return out
