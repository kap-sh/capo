"""Generated from Smithy shape ``com.amazonaws.sagemaker#DomainDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.domain_arn
    import capo_sagemaker.types.domain_id
    import capo_sagemaker.types.domain_name
    import capo_sagemaker.types.domain_status
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.string1024


class DomainDetails(TypedDict, closed=True):
    domain_arn: NotRequired["capo_sagemaker.types.domain_arn.DomainArn"]
    """<p>The domain's Amazon Resource Name (ARN).</p>"""
    domain_id: NotRequired["capo_sagemaker.types.domain_id.DomainId"]
    """<p>The domain ID.</p>"""
    domain_name: NotRequired["capo_sagemaker.types.domain_name.DomainName"]
    """<p>The domain name.</p>"""
    status: NotRequired["capo_sagemaker.types.domain_status.DomainStatus"]
    """<p>The status.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>The creation time.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>The last modified time.</p>"""
    url: NotRequired["capo_sagemaker.types.string1024.String1024"]
    """<p>The domain's URL.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DomainDetails:
    out: DomainDetails = {}  # type: ignore[typeddict-item]
    if data.get("DomainArn") is not None:
        out["domain_arn"] = data["DomainArn"]
    if data.get("DomainId") is not None:
        out["domain_id"] = data["DomainId"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.domain_status

        out["status"] = capo_sagemaker.types.domain_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
