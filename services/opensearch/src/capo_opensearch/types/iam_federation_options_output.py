"""Generated from Smithy shape ``com.amazonaws.opensearch#IAMFederationOptionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.iam_federation_roles_key
    import capo_opensearch.types.iam_federation_subject_key


class IAMFederationOptionsOutput(TypedDict, closed=True):
    enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Indicates whether IAM identity federation is currently enabled for the domain.</p>"""
    subject_key: NotRequired[
        "capo_opensearch.types.iam_federation_subject_key.IAMFederationSubjectKey"
    ]
    """<p>The configured key in the SAML assertion for the user's subject identifier.</p>"""
    roles_key: NotRequired[
        "capo_opensearch.types.iam_federation_roles_key.IAMFederationRolesKey"
    ]
    """<p>The configured key in the SAML assertion for the user's role information.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IAMFederationOptionsOutput:
    out: IAMFederationOptionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("SubjectKey") is not None:
        out["subject_key"] = data["SubjectKey"]
    if data.get("RolesKey") is not None:
        out["roles_key"] = data["RolesKey"]
    return out
