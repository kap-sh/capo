"""Generated from Smithy shape ``com.amazonaws.acmpca#PolicyQualifierInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm_pca.types.policy_qualifier_id
    import capo_acm_pca.types.qualifier


class PolicyQualifierInfo(TypedDict, closed=True):
    policy_qualifier_id: "capo_acm_pca.types.policy_qualifier_id.PolicyQualifierId"
    """<p>Identifies the qualifier modifying a <code>CertPolicyId</code>.</p>"""
    qualifier: "capo_acm_pca.types.qualifier.Qualifier"
    """<p>Defines the qualifier type. Amazon Web Services Private CA supports the use of a URI for a CPS qualifier in this field.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PolicyQualifierInfo) -> dict:
    out: dict = {}
    import capo_acm_pca.types.policy_qualifier_id

    out["PolicyQualifierId"] = (
        capo_acm_pca.types.policy_qualifier_id._serialize_aws_json_1_1(
            value["policy_qualifier_id"]
        )
    )
    import capo_acm_pca.types.qualifier

    out["Qualifier"] = capo_acm_pca.types.qualifier._serialize_aws_json_1_1(
        value["qualifier"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PolicyQualifierInfo) -> dict:
    out: dict = {}
    import capo_acm_pca.types.policy_qualifier_id

    out["PolicyQualifierId"] = capo_acm_pca.types.policy_qualifier_id._serialize_cbor(
        value["policy_qualifier_id"]
    )
    import capo_acm_pca.types.qualifier

    out["Qualifier"] = capo_acm_pca.types.qualifier._serialize_cbor(value["qualifier"])
    return out
