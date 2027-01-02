"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchListOutgoingTypedLinksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.next_token
    import capo_clouddirectory.types.typed_link_specifier_list


class BatchListOutgoingTypedLinksResponse(TypedDict, closed=True):
    typed_link_specifiers: NotRequired[
        "capo_clouddirectory.types.typed_link_specifier_list.TypedLinkSpecifierList"
    ]
    """<p>Returns a typed link specifier as output.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchListOutgoingTypedLinksResponse:
    out: BatchListOutgoingTypedLinksResponse = {}  # type: ignore[typeddict-item]
    if data.get("TypedLinkSpecifiers") is not None:
        import capo_clouddirectory.types.typed_link_specifier_list

        out["typed_link_specifiers"] = (
            capo_clouddirectory.types.typed_link_specifier_list._deserialize_json(
                data["TypedLinkSpecifiers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
