"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#ListCrossAccountAuthorizationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__list_of_cross_account_authorization
    import capo_route53_recovery_readiness.types.__string


class ListCrossAccountAuthorizationsResponse(TypedDict, closed=True):
    cross_account_authorizations: NotRequired[
        "capo_route53_recovery_readiness.types.__list_of_cross_account_authorization.__listOfCrossAccountAuthorization"
    ]
    """<p>A list of cross-account authorizations.</p>"""
    next_token: NotRequired["capo_route53_recovery_readiness.types.__string.__string"]
    """<p>The token that identifies which batch of results you want to see.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCrossAccountAuthorizationsResponse:
    out: ListCrossAccountAuthorizationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("crossAccountAuthorizations") is not None:
        import capo_route53_recovery_readiness.types.__list_of_cross_account_authorization

        out["cross_account_authorizations"] = (
            capo_route53_recovery_readiness.types.__list_of_cross_account_authorization._deserialize_json(
                data["crossAccountAuthorizations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
