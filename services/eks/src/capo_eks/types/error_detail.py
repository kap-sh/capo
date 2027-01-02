"""Generated from Smithy shape ``com.amazonaws.eks#ErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.error_code
    import capo_eks.types.string
    import capo_eks.types.string_list


class ErrorDetail(TypedDict, closed=True):
    error_code: NotRequired["capo_eks.types.error_code.ErrorCode"]
    """<p>A brief description of the error. </p> <ul> <li> <p> <b>SubnetNotFound</b>: We couldn't find one of the subnets associated with the cluster.</p> </li> <li> <p> <b>SecurityGroupNotFound</b>: We couldn't find one of the security groups associated with the cluster.</p> </li> <li> <p> <b>EniLimitReached</b>: You have reached the elastic network interface limit for your account.</p> </li> <li> <p> <b>IpNotAvailable</b>: A subnet associated with the cluster doesn't have any available IP addresses.</p> </li> <li> <p> <b>AccessDenied</b>: You don't have permissions to perform the specified operation.</p> </li> <li> <p> <b>OperationNotPermitted</b>: The service role associated with the cluster doesn't have the required access permissions for Amazon EKS.</p> </li> <li> <p> <b>VpcIdNotFound</b>: We couldn't find the VPC associated with the cluster.</p> </li> </ul>"""
    error_message: NotRequired["capo_eks.types.string.String"]
    """<p>A more complete description of the error.</p>"""
    resource_ids: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>An optional field that contains the resource IDs associated with the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorDetail:
    out: ErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("errorCode") is not None:
        import capo_eks.types.error_code

        out["error_code"] = capo_eks.types.error_code._deserialize_json(
            data["errorCode"]
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("resourceIds") is not None:
        import capo_eks.types.string_list

        out["resource_ids"] = capo_eks.types.string_list._deserialize_json(
            data["resourceIds"]
        )
    return out
