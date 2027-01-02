"""Generated from Smithy shape ``com.amazonaws.iam#ListServiceSpecificCredentialsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.boolean_type
    import capo_iam.types.response_marker_type
    import capo_iam.types.service_specific_credentials_list_type


class ListServiceSpecificCredentialsResponse(TypedDict, closed=True):
    service_specific_credentials: NotRequired[
        "capo_iam.types.service_specific_credentials_list_type.ServiceSpecificCredentialsListType"
    ]
    """<p>A list of structures that each contain details about a service-specific credential.</p>"""
    marker: NotRequired["capo_iam.types.response_marker_type.responseMarkerType"]
    """<p>When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a subsequent pagination request.</p>"""
    is_truncated: "capo_iam.types.boolean_type.booleanType"
    """<p>A flag that indicates whether there are more items to return. If your results were truncated, you can make a subsequent pagination request using the Marker request parameter to retrieve more items.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListServiceSpecificCredentialsResponse:
    out: ListServiceSpecificCredentialsResponse = {}  # type: ignore[typeddict-item]
    child_service_specific_credentials = el.find("ServiceSpecificCredentials")
    if child_service_specific_credentials is not None:
        import capo_iam.types.service_specific_credentials_list_type

        out["service_specific_credentials"] = (
            capo_iam.types.service_specific_credentials_list_type._deserialize_query(
                child_service_specific_credentials
            )
        )
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_is_truncated = el.find("IsTruncated")
    if child_is_truncated is not None:
        out["is_truncated"] = (child_is_truncated.text or "").lower() == "true"
    else:
        out["is_truncated"] = False
    return out
