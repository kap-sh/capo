"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfTemplateVersionResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.template_version_response

ListOfTemplateVersionResponse: TypeAlias = list[
    "capo_pinpoint.types.template_version_response.TemplateVersionResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfTemplateVersionResponse:
    import capo_pinpoint.types.template_version_response

    out: ListOfTemplateVersionResponse = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint.types.template_version_response._deserialize_json(item)
        )
    return out
