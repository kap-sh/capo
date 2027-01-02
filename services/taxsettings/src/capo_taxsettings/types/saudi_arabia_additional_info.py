"""Generated from Smithy shape ``com.amazonaws.taxsettings#SaudiArabiaAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.saudi_arabia_tax_registration_number_type


class SaudiArabiaAdditionalInfo(TypedDict, closed=True):
    tax_registration_number_type: NotRequired[
        "capo_taxsettings.types.saudi_arabia_tax_registration_number_type.SaudiArabiaTaxRegistrationNumberType"
    ]
    """<p> The tax registration number type. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SaudiArabiaAdditionalInfo) -> dict:
    out: dict = {}
    if "tax_registration_number_type" in value:
        import capo_taxsettings.types.saudi_arabia_tax_registration_number_type

        out["taxRegistrationNumberType"] = (
            capo_taxsettings.types.saudi_arabia_tax_registration_number_type._serialize_json(
                value["tax_registration_number_type"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SaudiArabiaAdditionalInfo:
    out: SaudiArabiaAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("taxRegistrationNumberType") is not None:
        import capo_taxsettings.types.saudi_arabia_tax_registration_number_type

        out["tax_registration_number_type"] = (
            capo_taxsettings.types.saudi_arabia_tax_registration_number_type._deserialize_json(
                data["taxRegistrationNumberType"]
            )
        )
    return out
