"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListTemplateVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.template_versions_response


class ListTemplateVersionsResponse(TypedDict, closed=True):
    template_versions_response: NotRequired[
        "capo_pinpoint.types.template_versions_response.TemplateVersionsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTemplateVersionsResponse:
    out: ListTemplateVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TemplateVersionsResponse") is not None:
        import capo_pinpoint.types.template_versions_response

        out["template_versions_response"] = (
            capo_pinpoint.types.template_versions_response._deserialize_json(
                data["TemplateVersionsResponse"]
            )
        )
    return out
