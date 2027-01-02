"""Generated from Smithy shape ``com.amazonaws.continuum#S3Configuration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.integration_s3_bucket_name
    import capo_continuum.types.integration_s3_external_id
    import capo_continuum.types.integration_s3_role_arn


class S3Configuration(TypedDict, closed=True):
    bucket: "capo_continuum.types.integration_s3_bucket_name.IntegrationS3BucketName"
    """<p>The bucket.</p>"""
    role_arn: "capo_continuum.types.integration_s3_role_arn.IntegrationS3RoleArn"
    """<p>The Amazon Resource Name (ARN) of the role.</p>"""
    external_id: (
        "capo_continuum.types.integration_s3_external_id.IntegrationS3ExternalId"
    )
    """<p>The identifier of the external.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: S3Configuration) -> dict:
    out: dict = {}
    out["bucket"] = value["bucket"]
    out["roleArn"] = value["role_arn"]
    out["externalId"] = value["external_id"]
    return out


def _redact_sensitive(value: S3Configuration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "external_id" in value:
        out["external_id"] = "*** Sensitive Data Redacted ***"
    return out
