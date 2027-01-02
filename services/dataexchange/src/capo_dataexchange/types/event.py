"""Generated from Smithy shape ``com.amazonaws.dataexchange#Event``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.revision_published


class Event(TypedDict, closed=True):
    revision_published: NotRequired[
        "capo_dataexchange.types.revision_published.RevisionPublished"
    ]
    """<p>What occurs to start the revision publish action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Event) -> dict:
    out: dict = {}
    if "revision_published" in value:
        import capo_dataexchange.types.revision_published

        out["RevisionPublished"] = (
            capo_dataexchange.types.revision_published._serialize_json(
                value["revision_published"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Event:
    out: Event = {}  # type: ignore[typeddict-item]
    if data.get("RevisionPublished") is not None:
        import capo_dataexchange.types.revision_published

        out["revision_published"] = (
            capo_dataexchange.types.revision_published._deserialize_json(
                data["RevisionPublished"]
            )
        )
    return out
