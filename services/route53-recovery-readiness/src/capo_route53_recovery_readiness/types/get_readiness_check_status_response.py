"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#GetReadinessCheckStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of_message
    import capo_route53_recovery_readiness.types.__list_of_resource_result
    import capo_route53_recovery_readiness.types.__string
    import capo_route53_recovery_readiness.types.readiness


class GetReadinessCheckStatusResponse(TypedDict, closed=True):
    messages: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of_message.__listOfMessage"
    ]
    """<p>Top level messages for readiness check status</p>"""
    next_token: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The token that identifies which batch of results you want to see.</p>"""
    readiness: NotRequired["capo_route53_recovery_readiness.types.readiness.Readiness"]
    """<p>The readiness at rule level.</p>"""
    resources: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of_resource_result.__listOfResourceResult"
    ]
    """<p>Summary of the readiness of resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetReadinessCheckStatusResponse:
    out: GetReadinessCheckStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("messages") is not None:
        import capo_route53_recovery_readiness.types.__list_of_message

        out["messages"] = (
            capo_route53_recovery_readiness.types.__list_of_message._deserialize_json(
                data["messages"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("readiness") is not None:
        import capo_route53_recovery_readiness.types.readiness

        out["readiness"] = (
            capo_route53_recovery_readiness.types.readiness._deserialize_json(
                data["readiness"]
            )
        )
    if data.get("resources") is not None:
        import capo_route53_recovery_readiness.types.__list_of_resource_result

        out["resources"] = (
            capo_route53_recovery_readiness.types.__list_of_resource_result._deserialize_json(
                data["resources"]
            )
        )
    return out
