"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#UseCasesAlternative``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.rationale
    import capo_marketplace_catalog.types.use_case_list


class UseCasesAlternative(TypedDict, closed=True):
    value: "capo_marketplace_catalog.types.use_case_list.UseCaseList"
    """<p>The proposed use cases, in ranked order.</p>"""
    rationale: "capo_marketplace_catalog.types.rationale.Rationale"
    """<p>Why this alternative is recommended.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UseCasesAlternative) -> dict:
    out: dict = {}
    import capo_marketplace_catalog.types.use_case_list

    out["Value"] = capo_marketplace_catalog.types.use_case_list.serialize_json(
        value["value"]
    )
    out["Rationale"] = value["rationale"]
    return out


def deserialize_json(data: dict) -> UseCasesAlternative:
    out: UseCasesAlternative = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        import capo_marketplace_catalog.types.use_case_list

        out["value"] = capo_marketplace_catalog.types.use_case_list.deserialize_json(
            data["Value"]
        )
    else:
        out["value"] = []
    if data.get("Rationale") is not None:
        out["rationale"] = data["Rationale"]
    else:
        out["rationale"] = ""
    return out
