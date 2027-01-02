"""Generated from Smithy shape ``com.amazonaws.taxsettings#GetTaxInheritanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.heritage_status


class GetTaxInheritanceResponse(TypedDict, closed=True):
    heritage_status: NotRequired[
        "capo_taxsettings.types.heritage_status.HeritageStatus"
    ]
    """<p>The tax inheritance status. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTaxInheritanceResponse:
    out: GetTaxInheritanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("heritageStatus") is not None:
        import capo_taxsettings.types.heritage_status

        out["heritage_status"] = (
            capo_taxsettings.types.heritage_status._deserialize_json(
                data["heritageStatus"]
            )
        )
    return out
