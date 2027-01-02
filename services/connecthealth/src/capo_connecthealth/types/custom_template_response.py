"""Generated from Smithy shape ``com.amazonaws.connecthealth#CustomTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connecthealth.types.custom_template_base


class CustomTemplateResponse(TypedDict, closed=True):
    template_type: NotRequired[
        "capo_connecthealth.types.custom_template_base.CustomTemplateBase"
    ]
    """<p>The base template type that was customized</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomTemplateResponse:
    out: CustomTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("templateType") is not None:
        import capo_connecthealth.types.custom_template_base

        out["template_type"] = (
            capo_connecthealth.types.custom_template_base._deserialize_json(
                data["templateType"]
            )
        )
    return out
