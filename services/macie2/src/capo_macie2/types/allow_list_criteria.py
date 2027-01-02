"""Generated from Smithy shape ``com.amazonaws.macie2#AllowListCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string_min1_max512_pattern_ss
    import capo_macie2.types.s3_words_list


class AllowListCriteria(TypedDict, closed=True):
    regex: NotRequired[
        "capo_macie2.types.__string_min1_max512_pattern_ss.__stringMin1Max512PatternSS"
    ]
    """<p>The regular expression (<i>regex</i>) that defines the text pattern to ignore. The expression can contain as many as 512 characters.</p>"""
    s3_words_list: NotRequired["capo_macie2.types.s3_words_list.S3WordsList"]
    """<p>The location and name of the S3 object that lists specific text to ignore.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AllowListCriteria) -> dict:
    out: dict = {}
    if "regex" in value:
        out["regex"] = value["regex"]
    if "s3_words_list" in value:
        import capo_macie2.types.s3_words_list

        out["s3WordsList"] = capo_macie2.types.s3_words_list._serialize_json(
            value["s3_words_list"]
        )
    return out


def _deserialize_json(data: dict) -> AllowListCriteria:
    out: AllowListCriteria = {}  # type: ignore[typeddict-item]
    if data.get("regex") is not None:
        out["regex"] = data["regex"]
    if data.get("s3WordsList") is not None:
        import capo_macie2.types.s3_words_list

        out["s3_words_list"] = capo_macie2.types.s3_words_list._deserialize_json(
            data["s3WordsList"]
        )
    return out
