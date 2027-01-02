"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.templates_response


class ListTemplatesResponse(TypedDict, closed=True):
    templates_response: NotRequired[
        "capo_pinpoint.types.templates_response.TemplatesResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTemplatesResponse:
    out: ListTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TemplatesResponse") is not None:
        import capo_pinpoint.types.templates_response

        out["templates_response"] = (
            capo_pinpoint.types.templates_response._deserialize_json(
                data["TemplatesResponse"]
            )
        )
    return out
