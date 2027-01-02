"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetProfileTemplateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_template


class GetProfileTemplateOutput(TypedDict, closed=True):
    profile_template: NotRequired[
        "capo_wellarchitected.types.profile_template.ProfileTemplate"
    ]
    """<p>The profile template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetProfileTemplateOutput:
    out: GetProfileTemplateOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProfileTemplate") is not None:
        import capo_wellarchitected.types.profile_template

        out["profile_template"] = (
            capo_wellarchitected.types.profile_template._deserialize_json(
                data["ProfileTemplate"]
            )
        )
    return out
