"""Generated from Smithy shape ``com.amazonaws.iam#ListWorkloadIdentityProviderOutboundSignersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.boolean_type
    import capo_iam.types.response_marker_type
    import capo_iam.types.workload_identity_outbound_signer_summary_list_type


class ListWorkloadIdentityProviderOutboundSignersResponse(TypedDict, closed=True):
    outbound_signers: "capo_iam.types.workload_identity_outbound_signer_summary_list_type.workloadIdentityOutboundSignerSummaryListType"
    """<p>The outbound signers on this page. The list is empty when the provider has no signers.</p>"""
    is_truncated: "capo_iam.types.boolean_type.booleanType"
    """<p>A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the <code>Marker</code> request parameter to retrieve more items. Note that IAM might return fewer than the <code>MaxItems</code> number of results even when there are more results available. We recommend that you check <code>IsTruncated</code> after every call to ensure that you receive all your results.</p>"""
    marker: NotRequired["capo_iam.types.response_marker_type.responseMarkerType"]
    """<p>When <code>IsTruncated</code> is <code>true</code>, this element is present and contains the value to use for the <code>Marker</code> parameter in a subsequent pagination request.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: ListWorkloadIdentityProviderOutboundSignersResponse,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_iam.types.workload_identity_outbound_signer_summary_list_type

    capo_iam.types.workload_identity_outbound_signer_summary_list_type.serialize_query(
        value["outbound_signers"], pairs, f"{key_prefix}OutboundSigners"
    )
    pairs.append(
        (
            f"{key_prefix}IsTruncated",
            "true" if value.get("is_truncated", False) else "false",
        )
    )
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))


def deserialize_query(
    el: Element,
) -> ListWorkloadIdentityProviderOutboundSignersResponse:
    out: ListWorkloadIdentityProviderOutboundSignersResponse = {}  # type: ignore[typeddict-item]
    child_outbound_signers = el.find("OutboundSigners")
    if child_outbound_signers is not None:
        import capo_iam.types.workload_identity_outbound_signer_summary_list_type

        out["outbound_signers"] = (
            capo_iam.types.workload_identity_outbound_signer_summary_list_type.deserialize_query(
                child_outbound_signers
            )
        )
    else:
        out["outbound_signers"] = []
    child_is_truncated = el.find("IsTruncated")
    if child_is_truncated is not None:
        out["is_truncated"] = (child_is_truncated.text or "").lower() == "true"
    else:
        out["is_truncated"] = False
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    return out
