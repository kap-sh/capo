"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchListIncomingTypedLinksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.next_token
    import capo_clouddirectory.types.typed_link_specifier_list


class BatchListIncomingTypedLinksResponse(TypedDict, closed=True):
    link_specifiers: NotRequired[
        "capo_clouddirectory.types.typed_link_specifier_list.TypedLinkSpecifierList"
    ]
    """<p>Returns one or more typed link specifiers as output.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchListIncomingTypedLinksResponse:
    out: BatchListIncomingTypedLinksResponse = {}  # type: ignore[typeddict-item]
    if data.get("LinkSpecifiers") is not None:
        import capo_clouddirectory.types.typed_link_specifier_list

        out["link_specifiers"] = (
            capo_clouddirectory.types.typed_link_specifier_list._deserialize_json(
                data["LinkSpecifiers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
