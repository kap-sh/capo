"""Generated from Smithy shape ``com.amazonaws.wellarchitected#UpdateReviewTemplateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.review_template


class UpdateReviewTemplateOutput(TypedDict, closed=True):
    review_template: NotRequired[
        "capo_wellarchitected.types.review_template.ReviewTemplate"
    ]
    """<p>A review template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateReviewTemplateOutput:
    out: UpdateReviewTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("ReviewTemplate") is not None:
        import capo_wellarchitected.types.review_template

        out["review_template"] = (
            capo_wellarchitected.types.review_template._deserialize_json(
                data["ReviewTemplate"]
            )
        )
    return out
