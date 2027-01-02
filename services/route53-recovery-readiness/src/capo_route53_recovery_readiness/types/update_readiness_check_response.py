"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#UpdateReadinessCheckResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string_max64_pattern_aazaz09_z
    import capo_route53_recovery_readiness.types.__string_max256
    import capo_route53_recovery_readiness.types.tags


class UpdateReadinessCheckResponse(TypedDict, closed=True):
    readiness_check_arn: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max256.__stringMax256"
    ]
    """<p>The Amazon Resource Name (ARN) associated with a readiness check.</p>"""
    readiness_check_name: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max64_pattern_aazaz09_z.__stringMax64PatternAAZAZ09Z"
    ]
    """<p>Name of a readiness check.</p>"""
    resource_set: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max64_pattern_aazaz09_z.__stringMax64PatternAAZAZ09Z"
    ]
    """<p>Name of the resource set to be checked.</p>"""
    tags: NotRequired["capo_route53_recovery_readiness.types.tags.Tags"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateReadinessCheckResponse:
    out: UpdateReadinessCheckResponse = {}  # type: ignore[typeddict-item]
    if data.get("readinessCheckArn") is not None:
        out["readiness_check_arn"] = data["readinessCheckArn"]
    if data.get("readinessCheckName") is not None:
        out["readiness_check_name"] = data["readinessCheckName"]
    if data.get("resourceSet") is not None:
        out["resource_set"] = data["resourceSet"]
    if data.get("tags") is not None:
        import capo_route53_recovery_readiness.types.tags

        out["tags"] = capo_route53_recovery_readiness.types.tags._deserialize_json(
            data["tags"]
        )
    return out
