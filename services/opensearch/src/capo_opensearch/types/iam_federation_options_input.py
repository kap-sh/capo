"""Generated from Smithy shape ``com.amazonaws.opensearch#IAMFederationOptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.iam_federation_roles_key
    import capo_opensearch.types.iam_federation_subject_key


class IAMFederationOptionsInput(TypedDict, closed=True):
    enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Specifies whether IAM identity federation is enabled for the OpenSearch domain.</p>"""
    subject_key: NotRequired[
        "capo_opensearch.types.iam_federation_subject_key.IAMFederationSubjectKey"
    ]
    """<p>The key in the SAML assertion that contains the user's subject identifier.</p>"""
    roles_key: NotRequired[
        "capo_opensearch.types.iam_federation_roles_key.IAMFederationRolesKey"
    ]
    """<p>The key in the SAML assertion that contains the user's role information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IAMFederationOptionsInput) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "subject_key" in value:
        out["SubjectKey"] = value["subject_key"]
    if "roles_key" in value:
        out["RolesKey"] = value["roles_key"]
    return out
