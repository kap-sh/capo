"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.domain_arn
    import capo_sagemaker.types.domain_id
    import capo_sagemaker.types.string1024


class CreateDomainResponse(TypedDict, closed=True):
    domain_arn: NotRequired["capo_sagemaker.types.domain_arn.DomainArn"]
    """<p>The Amazon Resource Name (ARN) of the created domain.</p>"""
    domain_id: NotRequired["capo_sagemaker.types.domain_id.DomainId"]
    """<p>The ID of the created domain.</p>"""
    url: NotRequired["capo_sagemaker.types.string1024.String1024"]
    """<p>The URL to the created domain.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDomainResponse:
    out: CreateDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainArn") is not None:
        out["domain_arn"] = data["DomainArn"]
    if data.get("DomainId") is not None:
        out["domain_id"] = data["DomainId"]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
