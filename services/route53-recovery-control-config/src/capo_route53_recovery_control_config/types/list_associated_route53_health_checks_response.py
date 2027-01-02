"""Generated from Smithy shape ``com.amazonaws.route53recoverycontrolconfig#ListAssociatedRoute53HealthChecksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_control_config.types.__list_of__string_max36_pattern_s
    import capo_route53_recovery_control_config.types.__string_min1_max8096_pattern_s


class ListAssociatedRoute53HealthChecksResponse(TypedDict, closed=True):
    health_check_ids: NotRequired[
        "capo_route53_recovery_control_config.types.__list_of__string_max36_pattern_s.__listOf__stringMax36PatternS"
    ]
    """<p>Identifiers for the health checks.</p>"""
    next_token: NotRequired[
        "capo_route53_recovery_control_config.types.__string_min1_max8096_pattern_s.__stringMin1Max8096PatternS"
    ]
    """<p>Next token for listing health checks.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssociatedRoute53HealthChecksResponse:
    out: ListAssociatedRoute53HealthChecksResponse = {}  # type: ignore[typeddict-item]
    if data.get("HealthCheckIds") is not None:
        import capo_route53_recovery_control_config.types.__list_of__string_max36_pattern_s

        out["health_check_ids"] = (
            capo_route53_recovery_control_config.types.__list_of__string_max36_pattern_s._deserialize_json(
                data["HealthCheckIds"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
