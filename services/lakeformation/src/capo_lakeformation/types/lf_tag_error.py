"""Generated from Smithy shape ``com.amazonaws.lakeformation#LFTagError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.error_detail
    import capo_lakeformation.types.lf_tag_pair


class LFTagError(TypedDict, closed=True):
    lf_tag: NotRequired["capo_lakeformation.types.lf_tag_pair.LFTagPair"]
    """<p>The key-name of the LF-tag.</p>"""
    error: NotRequired["capo_lakeformation.types.error_detail.ErrorDetail"]
    """<p>An error that occurred with the attachment or detachment of the LF-tag.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LFTagError:
    out: LFTagError = {}  # type: ignore[typeddict-item]
    if data.get("LFTag") is not None:
        import capo_lakeformation.types.lf_tag_pair

        out["lf_tag"] = capo_lakeformation.types.lf_tag_pair._deserialize_json(
            data["LFTag"]
        )
    if data.get("Error") is not None:
        import capo_lakeformation.types.error_detail

        out["error"] = capo_lakeformation.types.error_detail._deserialize_json(
            data["Error"]
        )
    return out
