"""Generated from Smithy shape ``com.amazonaws.taxsettings#PutSupplementalTaxRegistrationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.supplemental_tax_registration_entry


class PutSupplementalTaxRegistrationRequest(TypedDict, closed=True):
    tax_registration_entry: "capo_taxsettings.types.supplemental_tax_registration_entry.SupplementalTaxRegistrationEntry"
    """<p> The supplemental TRN information that will be stored for the caller account ID. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutSupplementalTaxRegistrationRequest) -> dict:
    out: dict = {}
    import capo_taxsettings.types.supplemental_tax_registration_entry

    out["taxRegistrationEntry"] = (
        capo_taxsettings.types.supplemental_tax_registration_entry._serialize_json(
            value["tax_registration_entry"]
        )
    )
    return out


def _redact_sensitive(value: PutSupplementalTaxRegistrationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tax_registration_entry" in value:
        out["tax_registration_entry"] = "*** Sensitive Data Redacted ***"
    return out
