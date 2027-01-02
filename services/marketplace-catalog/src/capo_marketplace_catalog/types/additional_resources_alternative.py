"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AdditionalResourcesAlternative``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.additional_resource_list
    import capo_marketplace_catalog.types.rationale


class AdditionalResourcesAlternative(TypedDict, closed=True):
    value: (
        "capo_marketplace_catalog.types.additional_resource_list.AdditionalResourceList"
    )
    """<p>The proposed additional resources.</p>"""
    rationale: "capo_marketplace_catalog.types.rationale.Rationale"
    """<p>Why this alternative is recommended.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AdditionalResourcesAlternative:
    out: AdditionalResourcesAlternative = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        import capo_marketplace_catalog.types.additional_resource_list

        out["value"] = (
            capo_marketplace_catalog.types.additional_resource_list._deserialize_json(
                data["Value"]
            )
        )
    else:
        out["value"] = []
    if data.get("Rationale") is not None:
        out["rationale"] = data["Rationale"]
    else:
        out["rationale"] = ""
    return out
