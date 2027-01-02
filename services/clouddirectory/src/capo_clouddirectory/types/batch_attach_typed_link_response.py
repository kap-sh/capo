"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchAttachTypedLinkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.typed_link_specifier


class BatchAttachTypedLinkResponse(TypedDict, closed=True):
    typed_link_specifier: NotRequired[
        "capo_clouddirectory.types.typed_link_specifier.TypedLinkSpecifier"
    ]
    """<p>Returns a typed link specifier as output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchAttachTypedLinkResponse:
    out: BatchAttachTypedLinkResponse = {}  # type: ignore[typeddict-item]
    if data.get("TypedLinkSpecifier") is not None:
        import capo_clouddirectory.types.typed_link_specifier

        out["typed_link_specifier"] = (
            capo_clouddirectory.types.typed_link_specifier._deserialize_json(
                data["TypedLinkSpecifier"]
            )
        )
    return out
