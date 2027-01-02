"""Generated from Smithy shape ``com.amazonaws.servicequotas#RequestedServiceQuotaChange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.applied_level_enum
    import capo_service_quotas.types.customer_service_engagement_id
    import capo_service_quotas.types.date_time
    import capo_service_quotas.types.global_quota
    import capo_service_quotas.types.quota_arn
    import capo_service_quotas.types.quota_code
    import capo_service_quotas.types.quota_context_info
    import capo_service_quotas.types.quota_name
    import capo_service_quotas.types.quota_unit
    import capo_service_quotas.types.quota_value
    import capo_service_quotas.types.request_id
    import capo_service_quotas.types.request_status
    import capo_service_quotas.types.request_type
    import capo_service_quotas.types.requester
    import capo_service_quotas.types.service_code
    import capo_service_quotas.types.service_name


class RequestedServiceQuotaChange(TypedDict, closed=True):
    id: NotRequired["capo_service_quotas.types.request_id.RequestId"]
    """<p>The unique identifier.</p>"""
    request_type: NotRequired["capo_service_quotas.types.request_type.RequestType"]
    """<p>The type of quota increase request. Possible values include:</p> <ul> <li> <p> <code>AutomaticManagement</code> - The request was automatically created by Service Quotas Automatic Management when quota utilization approached the limit.</p> </li> </ul> <p>If this field is not present, the request was manually created by a user.</p>"""
    case_id: NotRequired[
        "capo_service_quotas.types.customer_service_engagement_id.CustomerServiceEngagementId"
    ]
    """<p>The case ID.</p>"""
    service_code: NotRequired["capo_service_quotas.types.service_code.ServiceCode"]
    """<p>Specifies the service identifier. To find the service code value for an Amazon Web Services service, use the <a>ListServices</a> operation.</p>"""
    service_name: NotRequired["capo_service_quotas.types.service_name.ServiceName"]
    """<p>Specifies the service name.</p>"""
    quota_code: NotRequired["capo_service_quotas.types.quota_code.QuotaCode"]
    """<p>Specifies the quota identifier. To find the quota code for a specific quota, use the <a>ListServiceQuotas</a> operation, and look for the <code>QuotaCode</code> response in the output for the quota you want.</p>"""
    quota_name: NotRequired["capo_service_quotas.types.quota_name.QuotaName"]
    """<p>Specifies the quota name.</p>"""
    desired_value: NotRequired["capo_service_quotas.types.quota_value.QuotaValue"]
    """<p>The new, increased value for the quota.</p>"""
    status: NotRequired["capo_service_quotas.types.request_status.RequestStatus"]
    """<p>The state of the quota increase request.</p> <ul> <li> <p> <code>PENDING</code>: The quota increase request is under review by Amazon Web Services. </p> </li> <li> <p> <code>CASE_OPENED</code>: Service Quotas opened a support case to process the quota increase request. Follow-up on the support case for more information.</p> </li> <li> <p> <code>APPROVED</code>: The quota increase request is approved. </p> </li> <li> <p> <code>DENIED</code>: The quota increase request can't be approved by Service Quotas. Contact Amazon Web Services Support for more details.</p> </li> <li> <p> <code>NOT APPROVED</code>: The quota increase request can't be approved by Service Quotas. Contact Amazon Web Services Support for more details.</p> </li> <li> <p> <code>CASE_CLOSED</code>: The support case associated with this quota increase request was closed. Check the support case correspondence for the outcome of your quota request.</p> </li> <li> <p> <code>INVALID_REQUEST</code>: Service Quotas couldn't process your resource-level quota increase request because the Amazon Resource Name (ARN) specified as part of the <code>ContextId</code> is invalid.</p> </li> </ul>"""
    created: NotRequired["capo_service_quotas.types.date_time.DateTime"]
    """<p>The date and time when the quota increase request was received and the case ID was created.</p>"""
    last_updated: NotRequired["capo_service_quotas.types.date_time.DateTime"]
    """<p>The date and time of the most recent change.</p>"""
    requester: NotRequired["capo_service_quotas.types.requester.Requester"]
    """<p>The IAM identity of the requester.</p>"""
    quota_arn: NotRequired["capo_service_quotas.types.quota_arn.QuotaArn"]
    """<p>The Amazon Resource Name (ARN) of the quota.</p>"""
    global_quota: "capo_service_quotas.types.global_quota.GlobalQuota"
    """<p>Indicates whether the quota is global.</p>"""
    unit: NotRequired["capo_service_quotas.types.quota_unit.QuotaUnit"]
    """<p>The unit of measurement.</p>"""
    quota_requested_at_level: NotRequired[
        "capo_service_quotas.types.applied_level_enum.AppliedLevelEnum"
    ]
    """<p>Filters the response to return quota requests for the <code>ACCOUNT</code>, <code>RESOURCE</code>, or <code>ALL</code> levels. <code>ACCOUNT</code> is the default.</p>"""
    quota_context: NotRequired[
        "capo_service_quotas.types.quota_context_info.QuotaContextInfo"
    ]
    """<p>The context for this service quota.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RequestedServiceQuotaChange:
    out: RequestedServiceQuotaChange = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("RequestType") is not None:
        import capo_service_quotas.types.request_type

        out["request_type"] = (
            capo_service_quotas.types.request_type._deserialize_aws_json_1_1(
                data["RequestType"]
            )
        )
    if data.get("CaseId") is not None:
        out["case_id"] = data["CaseId"]
    if data.get("ServiceCode") is not None:
        out["service_code"] = data["ServiceCode"]
    if data.get("ServiceName") is not None:
        out["service_name"] = data["ServiceName"]
    if data.get("QuotaCode") is not None:
        out["quota_code"] = data["QuotaCode"]
    if data.get("QuotaName") is not None:
        out["quota_name"] = data["QuotaName"]
    if data.get("DesiredValue") is not None:
        out["desired_value"] = float(data["DesiredValue"])
    if data.get("Status") is not None:
        import capo_service_quotas.types.request_status

        out["status"] = (
            capo_service_quotas.types.request_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Created") is not None:
        import capo_service_quotas.types.date_time

        out["created"] = capo_service_quotas.types.date_time._deserialize_aws_json_1_1(
            data["Created"]
        )
    if data.get("LastUpdated") is not None:
        import capo_service_quotas.types.date_time

        out["last_updated"] = (
            capo_service_quotas.types.date_time._deserialize_aws_json_1_1(
                data["LastUpdated"]
            )
        )
    if data.get("Requester") is not None:
        out["requester"] = data["Requester"]
    if data.get("QuotaArn") is not None:
        out["quota_arn"] = data["QuotaArn"]
    if data.get("GlobalQuota") is not None:
        out["global_quota"] = data["GlobalQuota"]
    else:
        out["global_quota"] = False
    if data.get("Unit") is not None:
        out["unit"] = data["Unit"]
    if data.get("QuotaRequestedAtLevel") is not None:
        import capo_service_quotas.types.applied_level_enum

        out["quota_requested_at_level"] = (
            capo_service_quotas.types.applied_level_enum._deserialize_aws_json_1_1(
                data["QuotaRequestedAtLevel"]
            )
        )
    if data.get("QuotaContext") is not None:
        import capo_service_quotas.types.quota_context_info

        out["quota_context"] = (
            capo_service_quotas.types.quota_context_info._deserialize_aws_json_1_1(
                data["QuotaContext"]
            )
        )
    return out
