"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribeImageScanFindingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ecr_public.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ecr_public.types.image_identifier
    import capo_ecr_public.types.image_scan_findings
    import capo_ecr_public.types.image_scan_status
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name


class DescribeImageScanFindingsResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The registry ID that's associated with the request.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The repository name that's associated with the request.</p>"""
    image_id: NotRequired["capo_ecr_public.types.image_identifier.ImageIdentifier"]
    """<p>The image ID that's associated with the request.</p>"""
    image_scan_status: "capo_ecr_public.types.image_scan_status.ImageScanStatus"
    """<p>The current state of the scan.</p>"""
    image_scan_findings: NotRequired[
        "capo_ecr_public.types.image_scan_findings.ImageScanFindings"
    ]
    """<p>The information about the last completed image scan.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribeImageScanFindings</code> request. When the results of a <code>DescribeImageScanFindings</code> request exceed <code>maxResults</code>, you can use this value to retrieve the next page of results. If there are no more results to return, this value is <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeImageScanFindingsResponse) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "image_id" in value:
        import capo_ecr_public.types.image_identifier

        out["imageId"] = capo_ecr_public.types.image_identifier.serialize_aws_json_1_1(
            value["image_id"]
        )
    import capo_ecr_public.types.image_scan_status

    out["imageScanStatus"] = (
        capo_ecr_public.types.image_scan_status.serialize_aws_json_1_1(
            value["image_scan_status"]
        )
    )
    if "image_scan_findings" in value:
        import capo_ecr_public.types.image_scan_findings

        out["imageScanFindings"] = (
            capo_ecr_public.types.image_scan_findings.serialize_aws_json_1_1(
                value["image_scan_findings"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeImageScanFindingsResponse:
    out: DescribeImageScanFindingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("imageId") is not None:
        import capo_ecr_public.types.image_identifier

        out["image_id"] = (
            capo_ecr_public.types.image_identifier.deserialize_aws_json_1_1(
                data["imageId"]
            )
        )
    if data.get("imageScanStatus") is not None:
        import capo_ecr_public.types.image_scan_status

        out["image_scan_status"] = (
            capo_ecr_public.types.image_scan_status.deserialize_aws_json_1_1(
                data["imageScanStatus"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeImageScanFindingsResponse.image_scan_status required"
        )
    if data.get("imageScanFindings") is not None:
        import capo_ecr_public.types.image_scan_findings

        out["image_scan_findings"] = (
            capo_ecr_public.types.image_scan_findings.deserialize_aws_json_1_1(
                data["imageScanFindings"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
