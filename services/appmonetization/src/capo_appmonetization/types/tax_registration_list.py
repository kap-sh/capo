"""Generated from Smithy shape ``com.amazonaws.appmonetization#TaxRegistrationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.tax_registration

TaxRegistrationList: TypeAlias = list[
    "capo_appmonetization.types.tax_registration.TaxRegistration"
]


# --- restJson1 ser/de ---
def serialize_json(value: TaxRegistrationList) -> list:
    import capo_appmonetization.types.tax_registration

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.tax_registration.serialize_json(item))
    return out


def deserialize_json(data: list) -> TaxRegistrationList:
    import capo_appmonetization.types.tax_registration

    out: TaxRegistrationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.tax_registration.deserialize_json(item))
    return out


def redact_sensitive(value: TaxRegistrationList) -> list[Any]:
    import capo_appmonetization.types.tax_registration

    return [
        capo_appmonetization.types.tax_registration.redact_sensitive(item)
        for item in value
    ]
