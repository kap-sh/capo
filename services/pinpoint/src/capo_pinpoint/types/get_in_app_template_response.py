"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetInAppTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.in_app_template_response


class GetInAppTemplateResponse(TypedDict, closed=True):
    in_app_template_response: NotRequired[
        "capo_pinpoint.types.in_app_template_response.InAppTemplateResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInAppTemplateResponse:
    out: GetInAppTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("InAppTemplateResponse") is not None:
        import capo_pinpoint.types.in_app_template_response

        out["in_app_template_response"] = (
            capo_pinpoint.types.in_app_template_response._deserialize_json(
                data["InAppTemplateResponse"]
            )
        )
    return out
