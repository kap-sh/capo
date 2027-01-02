"""Generated from Smithy shape ``com.amazonaws.opensearch#SAMLOptionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.integer_class
    import capo_opensearch.types.saml_idp
    import capo_opensearch.types.string


class SAMLOptionsOutput(TypedDict, closed=True):
    enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>True if SAML is enabled.</p>"""
    idp: NotRequired["capo_opensearch.types.saml_idp.SAMLIdp"]
    """<p>Describes the SAML identity provider's information.</p>"""
    subject_key: NotRequired["capo_opensearch.types.string.String"]
    """<p>The key used for matching the SAML subject attribute.</p>"""
    roles_key: NotRequired["capo_opensearch.types.string.String"]
    """<p>The key used for matching the SAML roles attribute.</p>"""
    session_timeout_minutes: NotRequired[
        "capo_opensearch.types.integer_class.IntegerClass"
    ]
    """<p>The duration, in minutes, after which a user session becomes inactive.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SAMLOptionsOutput:
    out: SAMLOptionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("Idp") is not None:
        import capo_opensearch.types.saml_idp

        out["idp"] = capo_opensearch.types.saml_idp._deserialize_json(data["Idp"])
    if data.get("SubjectKey") is not None:
        out["subject_key"] = data["SubjectKey"]
    if data.get("RolesKey") is not None:
        out["roles_key"] = data["RolesKey"]
    if data.get("SessionTimeoutMinutes") is not None:
        out["session_timeout_minutes"] = data["SessionTimeoutMinutes"]
    return out
