"""Generated from Smithy shape ``com.amazonaws.lambdaweb#RevisionConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda_web.types.build_config
    import capo_lambda_web.types.description
    import capo_lambda_web.types.kms_key_arn
    import capo_lambda_web.types.service_config


class RevisionConfig(TypedDict, closed=True):
    description: NotRequired["capo_lambda_web.types.description.Description"]
    """<p>A description of the revision.</p>"""
    kms_key_arn: NotRequired["capo_lambda_web.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Resource Name (ARN) of the AWS Key Management Service (AWS KMS) key used to encrypt the revision's code and environment variables.</p>"""
    build_config: "capo_lambda_web.types.build_config.BuildConfig"
    """<p>The build configuration for the revision.</p>"""
    service_config: "capo_lambda_web.types.service_config.ServiceConfig"
    """<p>The service configuration for the revision.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RevisionConfig) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    import capo_lambda_web.types.build_config

    out["buildConfig"] = capo_lambda_web.types.build_config._serialize_json(
        value["build_config"]
    )
    import capo_lambda_web.types.service_config

    out["serviceConfig"] = capo_lambda_web.types.service_config._serialize_json(
        value["service_config"]
    )
    return out


def _redact_sensitive(value: RevisionConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "service_config" in value:
        import capo_lambda_web.types.service_config

        out["service_config"] = capo_lambda_web.types.service_config._redact_sensitive(
            value["service_config"]
        )
    return out
