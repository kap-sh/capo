"""Generated from Smithy shape ``com.amazonaws.iam#ResetServiceSpecificCredentialResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.service_specific_credential


class ResetServiceSpecificCredentialResponse(TypedDict, closed=True):
    service_specific_credential: NotRequired[
        "capo_iam.types.service_specific_credential.ServiceSpecificCredential"
    ]
    """<p>A structure with details about the updated service-specific credential, including the new password.</p> <important> <p>This is the <b>only</b> time that you can access the password. You cannot recover the password later, but you can reset it again.</p> </important>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ResetServiceSpecificCredentialResponse:
    out: ResetServiceSpecificCredentialResponse = {}  # type: ignore[typeddict-item]
    child_service_specific_credential = el.find("ServiceSpecificCredential")
    if child_service_specific_credential is not None:
        import capo_iam.types.service_specific_credential

        out["service_specific_credential"] = (
            capo_iam.types.service_specific_credential._deserialize_query(
                child_service_specific_credential
            )
        )
    return out


def _redact_sensitive(value: ResetServiceSpecificCredentialResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "service_specific_credential" in value:
        import capo_iam.types.service_specific_credential

        out["service_specific_credential"] = (
            capo_iam.types.service_specific_credential._redact_sensitive(
                value["service_specific_credential"]
            )
        )
    return out
