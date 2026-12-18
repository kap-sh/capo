"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#DeleteCrossAccountAuthorizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class DeleteCrossAccountAuthorizationRequest(TypedDict, closed=True):
    cross_account_authorization: (
        "capo_route53_recovery_readiness.types.__string.__string"
    )
    """<p>The cross-account authorization.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteCrossAccountAuthorizationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteCrossAccountAuthorizationRequest:
    out: DeleteCrossAccountAuthorizationRequest = {}  # type: ignore[typeddict-item]
    if data.get("CrossAccountAuthorization") is not None:
        out["cross_account_authorization"] = data["CrossAccountAuthorization"]
    else:
        out["cross_account_authorization"] = ""
    return out
