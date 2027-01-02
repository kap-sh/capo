"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#TagResourceInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.tags_map


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The ARN of the resource to tag.</p>"""
    tags: "capo_ssm_quicksetup.types.tags_map.TagsMap"
    """<p>Key-value pairs of metadata to assign to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_ssm_quicksetup.types.tags_map

    out["Tags"] = capo_ssm_quicksetup.types.tags_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: TagResourceInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
