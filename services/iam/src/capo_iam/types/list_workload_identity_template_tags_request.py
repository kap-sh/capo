"""Generated from Smithy shape ``com.amazonaws.iam#ListWorkloadIdentityTemplateTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.marker_type
    import capo_iam.types.max_items_type


class ListWorkloadIdentityTemplateTagsRequest(TypedDict, closed=True):
    workload_identity_template_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity template for which you want to see the list of tags.</p>"""
    marker: NotRequired["capo_iam.types.marker_type.markerType"]
    """<p>Use this parameter only when paginating results and only after you receive a response indicating that the results are truncated. Set it to the value of the <code>Marker</code> element in the response that you received to indicate where the next call should start.</p> <p>Omit it on the first call.</p>"""
    max_items: NotRequired["capo_iam.types.max_items_type.maxItemsType"]
    """<p>Use this only when paginating results to indicate the maximum number of tags you want in the response. If additional tags exist beyond the maximum you specify, the <code>IsTruncated</code> response element is <code>true</code>.</p> <p>There is no default value, so a request that omits this parameter leaves the page size to the service. IAM might return fewer results even when there are more results available. In that case, the <code>IsTruncated</code> response element returns <code>true</code>, and <code>Marker</code> contains a value to include in the subsequent call that tells the service where to continue from.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: ListWorkloadIdentityTemplateTagsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}WorkloadIdentityTemplateArn",
            str(value["workload_identity_template_arn"]),
        )
    )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "max_items" in value:
        pairs.append((f"{key_prefix}MaxItems", str(value["max_items"])))


def deserialize_query(el: Element) -> ListWorkloadIdentityTemplateTagsRequest:
    out: ListWorkloadIdentityTemplateTagsRequest = {}  # type: ignore[typeddict-item]
    child_workload_identity_template_arn = el.find("WorkloadIdentityTemplateArn")
    if child_workload_identity_template_arn is not None:
        out["workload_identity_template_arn"] = str(
            child_workload_identity_template_arn.text or ""
        )
    else:
        out["workload_identity_template_arn"] = ""
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    return out
