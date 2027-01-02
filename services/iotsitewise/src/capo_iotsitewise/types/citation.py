"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Citation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.content
    import capo_iotsitewise.types.reference


class Citation(TypedDict, closed=True):
    reference: NotRequired["capo_iotsitewise.types.reference.Reference"]
    """<p>Contains information about the data source.</p>"""
    content: NotRequired["capo_iotsitewise.types.content.Content"]
    """<p>Contains the cited text from the data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Citation:
    out: Citation = {}  # type: ignore[typeddict-item]
    if data.get("reference") is not None:
        import capo_iotsitewise.types.reference

        out["reference"] = capo_iotsitewise.types.reference._deserialize_json(
            data["reference"]
        )
    if data.get("content") is not None:
        import capo_iotsitewise.types.content

        out["content"] = capo_iotsitewise.types.content._deserialize_json(
            data["content"]
        )
    return out
