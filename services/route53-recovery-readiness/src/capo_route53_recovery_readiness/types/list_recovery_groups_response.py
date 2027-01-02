"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#ListRecoveryGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of_recovery_group_output
    import capo_route53_recovery_readiness.types.__string


class ListRecoveryGroupsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The token that identifies which batch of results you want to see.</p>"""
    recovery_groups: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of_recovery_group_output.__listOfRecoveryGroupOutput"
    ]
    """<p>A list of recovery groups.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRecoveryGroupsResponse:
    out: ListRecoveryGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("recoveryGroups") is not None:
        import capo_route53_recovery_readiness.types.__list_of_recovery_group_output

        out["recovery_groups"] = (
            capo_route53_recovery_readiness.types.__list_of_recovery_group_output._deserialize_json(
                data["recoveryGroups"]
            )
        )
    return out
