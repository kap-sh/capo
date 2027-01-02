"""Generated from Smithy shape ``com.amazonaws.socialmessaging#ListWhatsAppTemplateLibraryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_library_templates_list
    import capo_socialmessaging.types.next_token


class ListWhatsAppTemplateLibraryOutput(TypedDict, closed=True):
    meta_library_templates: NotRequired[
        "capo_socialmessaging.types.meta_library_templates_list.MetaLibraryTemplatesList"
    ]
    """<p>A list of templates from Meta's library.</p>"""
    next_token: NotRequired["capo_socialmessaging.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results, if any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWhatsAppTemplateLibraryOutput:
    out: ListWhatsAppTemplateLibraryOutput = {}  # type: ignore[typeddict-item]
    if data.get("metaLibraryTemplates") is not None:
        import capo_socialmessaging.types.meta_library_templates_list

        out["meta_library_templates"] = (
            capo_socialmessaging.types.meta_library_templates_list._deserialize_json(
                data["metaLibraryTemplates"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
