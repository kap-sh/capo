"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceConnectTlsCertificateAuthority``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class ServiceConnectTlsCertificateAuthority(TypedDict, closed=True):
    aws_pca_authority_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The ARN of the Amazon Web Services Private Certificate Authority certificate.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceConnectTlsCertificateAuthority) -> dict:
    out: dict = {}
    if "aws_pca_authority_arn" in value:
        out["awsPcaAuthorityArn"] = value["aws_pca_authority_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ServiceConnectTlsCertificateAuthority:
    out: ServiceConnectTlsCertificateAuthority = {}  # type: ignore[typeddict-item]
    if data.get("awsPcaAuthorityArn") is not None:
        out["aws_pca_authority_arn"] = data["awsPcaAuthorityArn"]
    return out
