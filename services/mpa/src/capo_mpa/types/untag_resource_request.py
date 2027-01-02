"""Generated from Smithy shape ``com.amazonaws.mpa#UntagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.string
    import capo_mpa.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_mpa.types.string.String"
    """<p>Amazon Resource Name (ARN) for the resource you want to untag.</p>"""
    tag_keys: "capo_mpa.types.tag_key_list.TagKeyList"
    """<p>Array of tag key-value pairs that you want to untag.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    import capo_mpa.types.tag_key_list

    out["TagKeys"] = capo_mpa.types.tag_key_list._serialize_json(value["tag_keys"])
    return out


def _redact_sensitive(value: UntagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tag_keys" in value:
        out["tag_keys"] = "*** Sensitive Data Redacted ***"
    return out
