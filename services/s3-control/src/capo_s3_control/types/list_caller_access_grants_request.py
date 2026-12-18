"""Generated from Smithy shape ``com.amazonaws.s3control#ListCallerAccessGrantsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.account_id
    import capo_s3_control.types.boolean
    import capo_s3_control.types.continuation_token
    import capo_s3_control.types.instance_scope
    import capo_s3_control.types.max_results
    import capo_s3_control.types.s3_prefix


class ListCallerAccessGrantsRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID of the S3 Access Grants instance.</p>"""
    grant_scope: NotRequired["capo_s3_control.types.s3_prefix.S3Prefix"]
    """<p>The S3 path of the data that you would like to access. Must start with <code>s3://</code>. You can optionally pass only the beginning characters of a path, and S3 Access Grants will search for all applicable grants for the path fragment. </p>"""
    next_token: NotRequired[
        "capo_s3_control.types.continuation_token.ContinuationToken"
    ]
    """<p>A pagination token to request the next page of results. Pass this value into a subsequent <code>List Caller Access Grants</code> request in order to retrieve the next page of results.</p> <p>If the caller's identity changes between requests, the request fails with an <code>InvalidNextToken</code> error. For example, this happens when the user is renamed. Start a new request without <code>NextToken</code>.</p>"""
    max_results: NotRequired["capo_s3_control.types.max_results.MaxResults"]
    """<p>The maximum number of access grants that you would like returned in the <code>List Caller Access Grants</code> response. If the results include the pagination token <code>NextToken</code>, make another call using the <code>NextToken</code> to determine if there are more results.</p>"""
    allowed_by_application: NotRequired["capo_s3_control.types.boolean.Boolean"]
    """<p>If this optional parameter is passed in the request, a filter is applied to the results. The results will include only the access grants for the caller's Identity Center application or for any other applications (<code>ALL</code>).</p> <p>Some sessions come from IAM federation or from an IAM Identity Center instance that uses the simplified experience for trusted identity propagation. The results for these sessions never include grants with an application ARN, so this filter doesn't change them.</p>"""
    instance_scope: NotRequired["capo_s3_control.types.instance_scope.InstanceScope"]
    """<p>The scope of S3 Access Grants instances to list grants from.</p> <ul> <li> <p> <code>SELF</code> – Lists grants from the instance of the Amazon Web Services account ID in the request.</p> </li> <li> <p> <code>ALL</code> – Lists grants from the instance of the Amazon Web Services account ID in the request and all instances shared with the caller's account through Amazon Web Services Resource Access Manager (RAM).</p> </li> </ul>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListCallerAccessGrantsRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListCallerAccessGrantsRequest:
    out: ListCallerAccessGrantsRequest = {}  # type: ignore[typeddict-item]
    child_grant_scope = el.find("GrantScope")
    if child_grant_scope is not None:
        out["grant_scope"] = str(child_grant_scope.text or "")
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_max_results = el.find("MaxResults")
    if child_max_results is not None:
        out["max_results"] = int(child_max_results.text or "")
    child_allowed_by_application = el.find("AllowedByApplication")
    if child_allowed_by_application is not None:
        out["allowed_by_application"] = (
            child_allowed_by_application.text or ""
        ).lower() == "true"
    child_instance_scope = el.find("InstanceScope")
    if child_instance_scope is not None:
        import capo_s3_control.types.instance_scope

        out["instance_scope"] = capo_s3_control.types.instance_scope.deserialize_xml(
            child_instance_scope
        )
    return out
