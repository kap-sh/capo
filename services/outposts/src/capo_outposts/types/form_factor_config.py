"""Generated from Smithy shape ``com.amazonaws.outposts#FormFactorConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.form_factor
    import capo_outposts.types.outpost_generation


class FormFactorConfig(TypedDict, closed=True):
    form_factor: NotRequired["capo_outposts.types.form_factor.FormFactor"]
    """<p>The form factor. Valid values are <code>RACK</code> for rack-based Outposts and <code>SERVER</code> for server-based Outposts.</p>"""
    outpost_generation: NotRequired[
        "capo_outposts.types.outpost_generation.OutpostGeneration"
    ]
    """<p>The Outpost generation. Valid values are <code>GENERATION_1</code> for first-generation rack deployments and <code>GENERATION_2</code> for second-generation rack deployments. This value is not set for server form factors.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FormFactorConfig:
    out: FormFactorConfig = {}  # type: ignore[typeddict-item]
    if data.get("FormFactor") is not None:
        import capo_outposts.types.form_factor

        out["form_factor"] = capo_outposts.types.form_factor._deserialize_json(
            data["FormFactor"]
        )
    if data.get("OutpostGeneration") is not None:
        import capo_outposts.types.outpost_generation

        out["outpost_generation"] = (
            capo_outposts.types.outpost_generation._deserialize_json(
                data["OutpostGeneration"]
            )
        )
    return out
