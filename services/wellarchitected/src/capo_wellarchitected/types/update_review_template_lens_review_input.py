"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateReviewTemplateLensReviewInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.notes
    import capo_wellarchitected.types.pillar_notes
    import capo_wellarchitected.types.template_arn


class UpdateReviewTemplateLensReviewInput(TypedDict, closed=True):
    template_arn: "capo_wellarchitected.types.template_arn.TemplateArn"
    """<p>The review template ARN.</p>"""
    lens_alias: "capo_wellarchitected.types.lens_alias.LensAlias"
    lens_notes: NotRequired["capo_wellarchitected.types.notes.Notes"]
    pillar_notes: NotRequired["capo_wellarchitected.types.pillar_notes.PillarNotes"]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateReviewTemplateLensReviewInput) -> dict:
    out: dict = {}
    if "lens_notes" in value:
        out["LensNotes"] = value["lens_notes"]
    if "pillar_notes" in value:
        import capo_wellarchitected.types.pillar_notes

        out["PillarNotes"] = capo_wellarchitected.types.pillar_notes._serialize_json(
            value["pillar_notes"]
        )
    return out
