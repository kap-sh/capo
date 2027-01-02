"""Generated from Smithy shape ``com.amazonaws.mediatailor#AudienceMedia``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__list_of_alternate_media
    import capo_mediatailor.types.__string


class AudienceMedia(TypedDict, closed=True):
    audience: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The Audience defined in AudienceMedia.</p>"""
    alternate_media: NotRequired[
        "capo_mediatailor.types.__list_of_alternate_media.__listOfAlternateMedia"
    ]
    """<p>The list of AlternateMedia defined in AudienceMedia.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AudienceMedia) -> dict:
    out: dict = {}
    if "audience" in value:
        out["Audience"] = value["audience"]
    if "alternate_media" in value:
        import capo_mediatailor.types.__list_of_alternate_media

        out["AlternateMedia"] = (
            capo_mediatailor.types.__list_of_alternate_media._serialize_json(
                value["alternate_media"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AudienceMedia:
    out: AudienceMedia = {}  # type: ignore[typeddict-item]
    if data.get("Audience") is not None:
        out["audience"] = data["Audience"]
    if data.get("AlternateMedia") is not None:
        import capo_mediatailor.types.__list_of_alternate_media

        out["alternate_media"] = (
            capo_mediatailor.types.__list_of_alternate_media._deserialize_json(
                data["AlternateMedia"]
            )
        )
    return out
