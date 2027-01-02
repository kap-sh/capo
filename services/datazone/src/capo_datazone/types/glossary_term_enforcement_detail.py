"""Generated from Smithy shape ``com.amazonaws.datazone#GlossaryTermEnforcementDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.glossary_term_identifiers


class GlossaryTermEnforcementDetail(TypedDict, closed=True):
    required_glossary_term_ids: NotRequired[
        "capo_datazone.types.glossary_term_identifiers.GlossaryTermIdentifiers"
    ]
    """<p>The ID of the required glossary term.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GlossaryTermEnforcementDetail) -> dict:
    out: dict = {}
    if "required_glossary_term_ids" in value:
        import capo_datazone.types.glossary_term_identifiers

        out["requiredGlossaryTermIds"] = (
            capo_datazone.types.glossary_term_identifiers._serialize_json(
                value["required_glossary_term_ids"]
            )
        )
    return out


def _deserialize_json(data: dict) -> GlossaryTermEnforcementDetail:
    out: GlossaryTermEnforcementDetail = {}  # type: ignore[typeddict-item]
    if data.get("requiredGlossaryTermIds") is not None:
        import capo_datazone.types.glossary_term_identifiers

        out["required_glossary_term_ids"] = (
            capo_datazone.types.glossary_term_identifiers._deserialize_json(
                data["requiredGlossaryTermIds"]
            )
        )
    return out
