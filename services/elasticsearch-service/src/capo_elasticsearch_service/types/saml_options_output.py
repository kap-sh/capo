"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#SAMLOptionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.boolean
    import capo_elasticsearch_service.types.integer_class
    import capo_elasticsearch_service.types.saml_idp
    import capo_elasticsearch_service.types.string


class SAMLOptionsOutput(TypedDict, closed=True):
    enabled: NotRequired["capo_elasticsearch_service.types.boolean.Boolean"]
    """<p>True if SAML is enabled.</p>"""
    idp: NotRequired["capo_elasticsearch_service.types.saml_idp.SAMLIdp"]
    """<p>Describes the SAML Identity Provider's information.</p>"""
    subject_key: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The key used for matching the SAML Subject attribute.</p>"""
    roles_key: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The key used for matching the SAML Roles attribute.</p>"""
    session_timeout_minutes: NotRequired[
        "capo_elasticsearch_service.types.integer_class.IntegerClass"
    ]
    """<p>The duration, in minutes, after which a user session becomes inactive.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SAMLOptionsOutput:
    out: SAMLOptionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("Idp") is not None:
        import capo_elasticsearch_service.types.saml_idp

        out["idp"] = capo_elasticsearch_service.types.saml_idp._deserialize_json(
            data["Idp"]
        )
    if data.get("SubjectKey") is not None:
        out["subject_key"] = data["SubjectKey"]
    if data.get("RolesKey") is not None:
        out["roles_key"] = data["RolesKey"]
    if data.get("SessionTimeoutMinutes") is not None:
        out["session_timeout_minutes"] = data["SessionTimeoutMinutes"]
    return out
