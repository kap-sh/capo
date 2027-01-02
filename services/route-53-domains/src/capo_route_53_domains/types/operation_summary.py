"""Generated from Smithy shape ``com.amazonaws.route53domains#OperationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_name
    import capo_route_53_domains.types.error_message
    import capo_route_53_domains.types.operation_id
    import capo_route_53_domains.types.operation_status
    import capo_route_53_domains.types.operation_type
    import capo_route_53_domains.types.status_flag
    import capo_route_53_domains.types.timestamp


class OperationSummary(TypedDict, closed=True):
    operation_id: NotRequired["capo_route_53_domains.types.operation_id.OperationId"]
    """<p>Identifier returned to track the requested action.</p>"""
    status: NotRequired["capo_route_53_domains.types.operation_status.OperationStatus"]
    """<p>The current status of the requested operation in the system.</p>"""
    type: NotRequired["capo_route_53_domains.types.operation_type.OperationType"]
    """<p>Type of the action requested.</p>"""
    submitted_date: NotRequired["capo_route_53_domains.types.timestamp.Timestamp"]
    """<p>The date when the request was submitted.</p>"""
    domain_name: NotRequired["capo_route_53_domains.types.domain_name.DomainName"]
    """<p> Name of the domain. </p>"""
    message: NotRequired["capo_route_53_domains.types.error_message.ErrorMessage"]
    """<p> Message about the operation. </p>"""
    status_flag: NotRequired["capo_route_53_domains.types.status_flag.StatusFlag"]
    """<p> Automatically checks whether there are no outstanding operations on domains that need customer attention. </p> <p> Valid values are:</p> <ul> <li> <p> <code>PENDING_ACCEPTANCE</code>: The operation is waiting for acceptance from the account that is receiving the domain.</p> </li> <li> <p> <code>PENDING_CUSTOMER_ACTION</code>: The operation is waiting for customer action, for example, returning an email.</p> </li> <li> <p> <code>PENDING_AUTHORIZATION</code>: The operation is waiting for the form of authorization. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ResendOperationAuthorization.html">ResendOperationAuthorization</a>.</p> </li> <li> <p> <code>PENDING_PAYMENT_VERIFICATION</code>: The operation is waiting for the payment method to validate.</p> </li> <li> <p> <code>PENDING_SUPPORT_CASE</code>: The operation includes a support case and is waiting for its resolution.</p> </li> </ul>"""
    last_updated_date: NotRequired["capo_route_53_domains.types.timestamp.Timestamp"]
    """<p> The date when the last change was made in Unix time format and Coordinated Universal Time (UTC). </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OperationSummary:
    out: OperationSummary = {}  # type: ignore[typeddict-item]
    if data.get("OperationId") is not None:
        out["operation_id"] = data["OperationId"]
    if data.get("Status") is not None:
        import capo_route_53_domains.types.operation_status

        out["status"] = (
            capo_route_53_domains.types.operation_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Type") is not None:
        import capo_route_53_domains.types.operation_type

        out["type"] = (
            capo_route_53_domains.types.operation_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("SubmittedDate") is not None:
        import capo_route_53_domains.types.timestamp

        out["submitted_date"] = (
            capo_route_53_domains.types.timestamp._deserialize_aws_json_1_1(
                data["SubmittedDate"]
            )
        )
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("StatusFlag") is not None:
        import capo_route_53_domains.types.status_flag

        out["status_flag"] = (
            capo_route_53_domains.types.status_flag._deserialize_aws_json_1_1(
                data["StatusFlag"]
            )
        )
    if data.get("LastUpdatedDate") is not None:
        import capo_route_53_domains.types.timestamp

        out["last_updated_date"] = (
            capo_route_53_domains.types.timestamp._deserialize_aws_json_1_1(
                data["LastUpdatedDate"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> OperationSummary:
    out: OperationSummary = {}  # type: ignore[typeddict-item]
    if data.get("OperationId") is not None:
        out["operation_id"] = data["OperationId"]
    if data.get("Status") is not None:
        import capo_route_53_domains.types.operation_status

        out["status"] = capo_route_53_domains.types.operation_status._deserialize_cbor(
            data["Status"]
        )
    if data.get("Type") is not None:
        import capo_route_53_domains.types.operation_type

        out["type"] = capo_route_53_domains.types.operation_type._deserialize_cbor(
            data["Type"]
        )
    if data.get("SubmittedDate") is not None:
        import capo_route_53_domains.types.timestamp

        out["submitted_date"] = capo_route_53_domains.types.timestamp._deserialize_cbor(
            data["SubmittedDate"]
        )
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("StatusFlag") is not None:
        import capo_route_53_domains.types.status_flag

        out["status_flag"] = capo_route_53_domains.types.status_flag._deserialize_cbor(
            data["StatusFlag"]
        )
    if data.get("LastUpdatedDate") is not None:
        import capo_route_53_domains.types.timestamp

        out["last_updated_date"] = (
            capo_route_53_domains.types.timestamp._deserialize_cbor(
                data["LastUpdatedDate"]
            )
        )
    return out
