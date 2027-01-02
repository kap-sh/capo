"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__map_of__string_min0_max256_pattern_s


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired[
        "capo_route53_recovery_control_config.types.__map_of__string_min0_max256_pattern_s.__mapOf__stringMin0Max256PatternS"
    ]
    """<p>The tags associated with the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_route53_recovery_control_config.types.__map_of__string_min0_max256_pattern_s

        out["tags"] = (
            capo_route53_recovery_control_config.types.__map_of__string_min0_max256_pattern_s._deserialize_json(
                data["Tags"]
            )
        )
    return out
