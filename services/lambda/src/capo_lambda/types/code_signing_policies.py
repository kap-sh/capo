"""Generated from Smithy shape ``com.amazonaws.lambda#CodeSigningPolicies``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.code_signing_policy


class CodeSigningPolicies(TypedDict, closed=True):
    untrusted_artifact_on_deployment: NotRequired[
        "capo_lambda.types.code_signing_policy.CodeSigningPolicy"
    ]
    """<p>Code signing configuration policy for deployment validation failure. If you set the policy to <code>Enforce</code>, Lambda blocks the deployment request if signature validation checks fail. If you set the policy to <code>Warn</code>, Lambda allows the deployment and issues a new Amazon CloudWatch metric (<code>SignatureValidationErrors</code>) and also stores the warning in the CloudTrail log.</p> <p>Default value: <code>Warn</code> </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CodeSigningPolicies) -> dict:
    out: dict = {}
    if "untrusted_artifact_on_deployment" in value:
        import capo_lambda.types.code_signing_policy

        out["UntrustedArtifactOnDeployment"] = (
            capo_lambda.types.code_signing_policy._serialize_json(
                value["untrusted_artifact_on_deployment"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CodeSigningPolicies:
    out: CodeSigningPolicies = {}  # type: ignore[typeddict-item]
    if data.get("UntrustedArtifactOnDeployment") is not None:
        import capo_lambda.types.code_signing_policy

        out["untrusted_artifact_on_deployment"] = (
            capo_lambda.types.code_signing_policy._deserialize_json(
                data["UntrustedArtifactOnDeployment"]
            )
        )
    return out
