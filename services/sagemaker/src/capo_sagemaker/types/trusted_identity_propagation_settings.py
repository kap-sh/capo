"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrustedIdentityPropagationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_status


class TrustedIdentityPropagationSettings(TypedDict, closed=True):
    status: NotRequired["capo_sagemaker.types.feature_status.FeatureStatus"]
    """<p>The status of Trusted Identity Propagation (TIP) at the SageMaker domain level. </p> <p>When disabled, standard IAM role-based access is used. </p> <p>When enabled:</p> <ul> <li> <p>User identities from IAM Identity Center are propagated through the application to TIP enabled Amazon Web Services services.</p> </li> <li> <p>New applications or existing applications that are automatically patched, will use the domain level configuration.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrustedIdentityPropagationSettings) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_sagemaker.types.feature_status

        out["Status"] = capo_sagemaker.types.feature_status._serialize_aws_json_1_1(
            value["status"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> TrustedIdentityPropagationSettings:
    out: TrustedIdentityPropagationSettings = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.feature_status

        out["status"] = capo_sagemaker.types.feature_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out
