"""Generated from Smithy shape ``com.amazonaws.codecommit#ReactionValueFormats``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.reaction_emoji
    import capo_codecommit.types.reaction_short_code
    import capo_codecommit.types.reaction_unicode


class ReactionValueFormats(TypedDict, closed=True):
    emoji: NotRequired["capo_codecommit.types.reaction_emoji.ReactionEmoji"]
    """<p>The Emoji Version 1.0 graphic of the reaction. These graphics are interpreted slightly differently on different operating systems.</p>"""
    short_code: NotRequired[
        "capo_codecommit.types.reaction_short_code.ReactionShortCode"
    ]
    """<p>The emoji short code for the reaction. Short codes are interpreted slightly differently on different operating systems. </p>"""
    unicode: NotRequired["capo_codecommit.types.reaction_unicode.ReactionUnicode"]
    """<p>The Unicode codepoint for the reaction.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReactionValueFormats:
    out: ReactionValueFormats = {}  # type: ignore[typeddict-item]
    if data.get("emoji") is not None:
        out["emoji"] = data["emoji"]
    if data.get("shortCode") is not None:
        out["short_code"] = data["shortCode"]
    if data.get("unicode") is not None:
        out["unicode"] = data["unicode"]
    return out
