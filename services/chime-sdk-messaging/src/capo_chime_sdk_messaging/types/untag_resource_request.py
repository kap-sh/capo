"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#UntagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.chime_arn
    import capo_chime_sdk_messaging.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_chime_sdk_messaging.types.chime_arn.ChimeArn"
    """<p>The resource ARN.</p>"""
    tag_keys: "capo_chime_sdk_messaging.types.tag_key_list.TagKeyList"
    """<p>The tag keys.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_chime_sdk_messaging.types.tag_key_list

    out["TagKeys"] = capo_chime_sdk_messaging.types.tag_key_list._serialize_json(
        value["tag_keys"]
    )
    return out


def _redact_sensitive(value: UntagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tag_keys" in value:
        import capo_chime_sdk_messaging.types.tag_key_list

        out["tag_keys"] = capo_chime_sdk_messaging.types.tag_key_list._redact_sensitive(
            value["tag_keys"]
        )
    return out
