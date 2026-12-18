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
def serialize_json(value: UpdateReviewTemplateLensReviewInput) -> dict:
    out: dict = {}
    if "lens_notes" in value:
        out["LensNotes"] = value["lens_notes"]
    if "pillar_notes" in value:
        import capo_wellarchitected.types.pillar_notes

        out["PillarNotes"] = capo_wellarchitected.types.pillar_notes.serialize_json(
            value["pillar_notes"]
        )
    return out


def deserialize_json(data: dict) -> UpdateReviewTemplateLensReviewInput:
    out: UpdateReviewTemplateLensReviewInput = {}  # type: ignore[typeddict-item]
    if data.get("TemplateArn") is not None:
        out["template_arn"] = data["TemplateArn"]
    else:
        out["template_arn"] = ""
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    else:
        out["lens_alias"] = ""
    if data.get("LensNotes") is not None:
        out["lens_notes"] = data["LensNotes"]
    if data.get("PillarNotes") is not None:
        import capo_wellarchitected.types.pillar_notes

        out["pillar_notes"] = capo_wellarchitected.types.pillar_notes.deserialize_json(
            data["PillarNotes"]
        )
    return out
