"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#TagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.arn
    import capo_chime_sdk_voice.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_chime_sdk_voice.types.arn.Arn"
    """<p>The ARN of the resource being tagged. </p>"""
    tags: "capo_chime_sdk_voice.types.tag_list.TagList"
    """<p>A list of the tags being added to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_chime_sdk_voice.types.tag_list

    out["Tags"] = capo_chime_sdk_voice.types.tag_list._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: TagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "resource_arn" in value:
        out["resource_arn"] = "*** Sensitive Data Redacted ***"
    if "tags" in value:
        import capo_chime_sdk_voice.types.tag_list

        out["tags"] = capo_chime_sdk_voice.types.tag_list._redact_sensitive(
            value["tags"]
        )
    return out
