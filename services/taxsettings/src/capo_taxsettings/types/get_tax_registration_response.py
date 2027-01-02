"""Generated from Smithy shape ``com.amazonaws.taxsettings#GetTaxRegistrationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.tax_registration


class GetTaxRegistrationResponse(TypedDict, closed=True):
    tax_registration: NotRequired[
        "capo_taxsettings.types.tax_registration.TaxRegistration"
    ]
    """<p>TRN information of the account mentioned in the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTaxRegistrationResponse:
    out: GetTaxRegistrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("taxRegistration") is not None:
        import capo_taxsettings.types.tax_registration

        out["tax_registration"] = (
            capo_taxsettings.types.tax_registration._deserialize_json(
                data["taxRegistration"]
            )
        )
    return out


def _redact_sensitive(value: GetTaxRegistrationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tax_registration" in value:
        out["tax_registration"] = "*** Sensitive Data Redacted ***"
    return out
