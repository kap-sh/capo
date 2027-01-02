"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#UpdateRecoveryGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of__string
    import capo_route53_recovery_readiness.types.__string_max64_pattern_aazaz09_z
    import capo_route53_recovery_readiness.types.__string_max256
    import capo_route53_recovery_readiness.types.tags


class UpdateRecoveryGroupResponse(TypedDict, closed=True):
    cells: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of__string.__listOf__string"
    ]
    """<p>A list of a cell's Amazon Resource Names (ARNs).</p>"""
    recovery_group_arn: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max256.__stringMax256"
    ]
    """<p>The Amazon Resource Name (ARN) for the recovery group.</p>"""
    recovery_group_name: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max64_pattern_aazaz09_z.__stringMax64PatternAAZAZ09Z"
    ]
    """<p>The name of the recovery group.</p>"""
    tags: NotRequired["capo_route53_recovery_readiness.types.tags.Tags"]
    """<p>The tags associated with the recovery group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateRecoveryGroupResponse:
    out: UpdateRecoveryGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("cells") is not None:
        import capo_route53_recovery_readiness.types.__list_of__string

        out["cells"] = (
            capo_route53_recovery_readiness.types.__list_of__string._deserialize_json(
                data["cells"]
            )
        )
    if data.get("recoveryGroupArn") is not None:
        out["recovery_group_arn"] = data["recoveryGroupArn"]
    if data.get("recoveryGroupName") is not None:
        out["recovery_group_name"] = data["recoveryGroupName"]
    if data.get("tags") is not None:
        import capo_route53_recovery_readiness.types.tags

        out["tags"] = capo_route53_recovery_readiness.types.tags._deserialize_json(
            data["tags"]
        )
    return out
