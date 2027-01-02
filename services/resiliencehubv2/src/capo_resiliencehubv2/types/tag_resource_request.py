"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_resiliencehubv2.types.arn.Arn"
    tags: "capo_resiliencehubv2.types.tag_map.TagMap"


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_resiliencehubv2.types.tag_map

    out["tags"] = capo_resiliencehubv2.types.tag_map._serialize_json(value["tags"])
    return out


def _redact_sensitive(value: TagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        out["tags"] = "*** Sensitive Data Redacted ***"
    return out
