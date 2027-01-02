"""Generated from Smithy shape ``com.amazonaws.appmesh#ListenerTlsValidationContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.listener_tls_validation_context_trust
    import capo_app_mesh.types.subject_alternative_names


class ListenerTlsValidationContext(TypedDict, closed=True):
    trust: "capo_app_mesh.types.listener_tls_validation_context_trust.ListenerTlsValidationContextTrust"
    """<p>A reference to where to retrieve the trust chain when validating a peer’s Transport Layer Security (TLS) certificate.</p>"""
    subject_alternative_names: NotRequired[
        "capo_app_mesh.types.subject_alternative_names.SubjectAlternativeNames"
    ]
    """<p>A reference to an object that represents the SANs for a listener's Transport Layer Security (TLS) validation context.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListenerTlsValidationContext) -> dict:
    out: dict = {}
    import capo_app_mesh.types.listener_tls_validation_context_trust

    out["trust"] = (
        capo_app_mesh.types.listener_tls_validation_context_trust._serialize_json(
            value["trust"]
        )
    )
    if "subject_alternative_names" in value:
        import capo_app_mesh.types.subject_alternative_names

        out["subjectAlternativeNames"] = (
            capo_app_mesh.types.subject_alternative_names._serialize_json(
                value["subject_alternative_names"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ListenerTlsValidationContext:
    out: ListenerTlsValidationContext = {}  # type: ignore[typeddict-item]
    if data.get("trust") is not None:
        import capo_app_mesh.types.listener_tls_validation_context_trust

        out["trust"] = (
            capo_app_mesh.types.listener_tls_validation_context_trust._deserialize_json(
                data["trust"]
            )
        )
    else:
        out["trust"] = {"$unknown": {"name": ""}}
    if data.get("subjectAlternativeNames") is not None:
        import capo_app_mesh.types.subject_alternative_names

        out["subject_alternative_names"] = (
            capo_app_mesh.types.subject_alternative_names._deserialize_json(
                data["subjectAlternativeNames"]
            )
        )
    return out
