"""Generated from Smithy shape ``com.amazonaws.taxsettings#BatchDeleteTaxRegistrationErrors``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_taxsettings.types.batch_delete_tax_registration_error

BatchDeleteTaxRegistrationErrors: TypeAlias = list[
    "capo_taxsettings.types.batch_delete_tax_registration_error.BatchDeleteTaxRegistrationError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDeleteTaxRegistrationErrors:
    import capo_taxsettings.types.batch_delete_tax_registration_error

    out: BatchDeleteTaxRegistrationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_taxsettings.types.batch_delete_tax_registration_error._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: BatchDeleteTaxRegistrationErrors) -> list[Any]:
    import capo_taxsettings.types.batch_delete_tax_registration_error

    return [
        capo_taxsettings.types.batch_delete_tax_registration_error._redact_sensitive(
            item
        )
        for item in value
    ]
