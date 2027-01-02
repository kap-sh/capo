"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfTemplateResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.template_response

ListOfTemplateResponse: TypeAlias = list[
    "capo_pinpoint.types.template_response.TemplateResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfTemplateResponse:
    import capo_pinpoint.types.template_response

    out: ListOfTemplateResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.template_response._deserialize_json(item))
    return out
