"""Generated from Smithy shape ``com.amazonaws.securityir#SecurityIncidentResponse``."""

import datetime
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_security_ir._auth._signers
import capo_security_ir._auth._sigv4
from capo_security_ir._auth._identity import Credentials
from capo_security_ir._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_security_ir._auth._zapros_handler import AuthMiddleware
from capo_security_ir._pagination import resolve_path as _resolve_path
from capo_security_ir._resources.security_incident_response.case import AsyncCase
from capo_security_ir._resources.security_incident_response.membership import (
    AsyncMembership,
)
from capo_security_ir._services._aws_config import aaws_config
from capo_security_ir._services._pipeline import (
    AsyncInterceptor,
    AsyncOperationOptions,
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    RateLimiter,
    RetryQuota,
    aexecute_pipeline,
    alog_operation,
    arate_limit,
    aretry,
)

if TYPE_CHECKING:
    import capo_security_ir.types.arn
    import capo_security_ir.types.attachment_id
    import capo_security_ir.types.aws_account_ids
    import capo_security_ir.types.batch_get_member_account_details_request
    import capo_security_ir.types.batch_get_member_account_details_response
    import capo_security_ir.types.cancel_membership_request
    import capo_security_ir.types.cancel_membership_response
    import capo_security_ir.types.case_description
    import capo_security_ir.types.case_edit_item
    import capo_security_ir.types.case_id
    import capo_security_ir.types.case_metadata
    import capo_security_ir.types.case_title
    import capo_security_ir.types.close_case_request
    import capo_security_ir.types.close_case_response
    import capo_security_ir.types.comment_body
    import capo_security_ir.types.comment_id
    import capo_security_ir.types.content_length
    import capo_security_ir.types.create_case_comment_request
    import capo_security_ir.types.create_case_comment_response
    import capo_security_ir.types.create_case_request
    import capo_security_ir.types.create_case_response
    import capo_security_ir.types.create_membership_request
    import capo_security_ir.types.create_membership_response
    import capo_security_ir.types.engagement_type
    import capo_security_ir.types.feedback_comment
    import capo_security_ir.types.file_name
    import capo_security_ir.types.get_case_attachment_download_url_request
    import capo_security_ir.types.get_case_attachment_download_url_response
    import capo_security_ir.types.get_case_attachment_upload_url_request
    import capo_security_ir.types.get_case_attachment_upload_url_response
    import capo_security_ir.types.get_case_request
    import capo_security_ir.types.get_case_response
    import capo_security_ir.types.get_finding_metrics_request
    import capo_security_ir.types.get_finding_metrics_response
    import capo_security_ir.types.get_membership_request
    import capo_security_ir.types.get_membership_response
    import capo_security_ir.types.impacted_accounts
    import capo_security_ir.types.impacted_aws_region_list
    import capo_security_ir.types.impacted_services_list
    import capo_security_ir.types.incident_response_team
    import capo_security_ir.types.investigation_action
    import capo_security_ir.types.list_case_edits_request
    import capo_security_ir.types.list_case_edits_response
    import capo_security_ir.types.list_cases_item
    import capo_security_ir.types.list_cases_request
    import capo_security_ir.types.list_cases_response
    import capo_security_ir.types.list_comments_item
    import capo_security_ir.types.list_comments_request
    import capo_security_ir.types.list_comments_response
    import capo_security_ir.types.list_investigations_request
    import capo_security_ir.types.list_investigations_response
    import capo_security_ir.types.list_membership_item
    import capo_security_ir.types.list_memberships_request
    import capo_security_ir.types.list_memberships_response
    import capo_security_ir.types.list_tags_for_resource_input
    import capo_security_ir.types.list_tags_for_resource_output
    import capo_security_ir.types.membership_accounts_configurations_update
    import capo_security_ir.types.membership_id
    import capo_security_ir.types.membership_name
    import capo_security_ir.types.opt_in_features
    import capo_security_ir.types.resolver_type
    import capo_security_ir.types.result_id
    import capo_security_ir.types.self_managed_case_status
    import capo_security_ir.types.send_feedback_request
    import capo_security_ir.types.send_feedback_response
    import capo_security_ir.types.tag_keys
    import capo_security_ir.types.tag_map
    import capo_security_ir.types.tag_resource_input
    import capo_security_ir.types.tag_resource_output
    import capo_security_ir.types.threat_actor_ip_list
    import capo_security_ir.types.untag_resource_input
    import capo_security_ir.types.untag_resource_output
    import capo_security_ir.types.update_case_comment_request
    import capo_security_ir.types.update_case_comment_response
    import capo_security_ir.types.update_case_request
    import capo_security_ir.types.update_case_response
    import capo_security_ir.types.update_case_status_request
    import capo_security_ir.types.update_case_status_response
    import capo_security_ir.types.update_membership_request
    import capo_security_ir.types.update_membership_response
    import capo_security_ir.types.update_resolver_type_request
    import capo_security_ir.types.update_resolver_type_response
    import capo_security_ir.types.usefulness_rating
    import capo_security_ir.types.watchers


class AsyncSecurityIRClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncSecurityIRClient:
    """A client for the ``SecurityIR`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        region: The value of the ``AWS::Region`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
    """

    def __init__(
        self,
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        region: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = AsyncClient(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = RetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = RateLimiter()
        if credentials is not None and credentials_provider is not None:
            warnings.warn(
                "Both credentials and credentials_provider given; provider takes precedence"
            )
        resolved_credentials_provider: IdentityProvider[Credentials] | None = (
            credentials_provider
        )
        if resolved_credentials_provider is None and credentials is not None:
            resolved_credentials_provider = StaticAwsCredentialsProvider(credentials)
        if resolved_credentials_provider is None and credentials is None:
            resolved_credentials_provider = default_aws_credentials_chain(
                AsyncClient(raw_handler), region=region
            )
        self._config = AsyncSecurityIRClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.case = AsyncCase(self)
        self.membership = AsyncMembership(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncSecurityIRClientConfig = config_overrides or {}
        interceptors_: list[AsyncInterceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aaws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(alog_operation(operation_logging))
        interceptors_.append(aretry())
        interceptors_.append(arate_limit())
        options_: AsyncOperationOptions = AsyncOperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_security_ir.types.arn.Arn",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> (
        "capo_security_ir.types.list_tags_for_resource_output.ListTagsForResourceOutput"
    ):
        """<p>Returns currently configured tags on a resource.</p>

        Args:
            resource_arn (str): <p>Required element for ListTagsForResource to provide the ARN to identify a specific resource.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListTagsForResource

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:security-ir:us-west-1:123456789012:membership/m-abcd1234efgh')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_security_ir._operations.security_incident_response.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_security_ir.types.list_tags_for_resource_input.ListTagsForResourceInput = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def tag_resource(
        self,
        *,
        resource_arn: "capo_security_ir.types.arn.Arn",
        tags: "capo_security_ir.types.tag_map.TagMap",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.tag_resource_output.TagResourceOutput":
        """<p>Adds a tag(s) to a designated resource.</p>

        Args:
            resource_arn (str): <p>Required element for TagResource to identify the ARN for the resource to add a tag to.</p>
            tags (dict[str, str]): <p>Required element for ListTagsForResource to provide the content for a tag.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke TagResource

            >>> await client.tag_resource(resource_arn='arn:aws:security-ir:us-west-1:123456789012:membership/m-abcd1234efgh', tags={'key': 'example-tag-key', 'value': 'example-tag-value'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_security_ir._operations.security_incident_response.tag_resource

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_security_ir.types.tag_resource_input.TagResourceInput = {
            "resource_arn": resource_arn,
            "tags": tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def untag_resource(
        self,
        *,
        resource_arn: "capo_security_ir.types.arn.Arn",
        tag_keys: "capo_security_ir.types.tag_keys.TagKeys",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.untag_resource_output.UntagResourceOutput":
        """<p>Removes a tag(s) from a designate resource.</p>

        Args:
            resource_arn (str): <p>Required element for UnTagResource to identify the ARN for the resource to remove a tag from.</p>
            tag_keys (list[str]): <p>Required element for UnTagResource to identify tag to remove.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke UntagResource

            >>> await client.untag_resource(resource_arn='arn:aws:security-ir:us-west-1:123456789012:membership/m-abcd1234efgh', tag_keys=['example-tag-key'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_security_ir._operations.security_incident_response.untag_resource

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_security_ir.types.untag_resource_input.UntagResourceInput = {
            "resource_arn": resource_arn,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_case(
        self,
        *,
        resolver_type: "capo_security_ir.types.resolver_type.ResolverType",
        title: "capo_security_ir.types.case_title.CaseTitle",
        description: "capo_security_ir.types.case_description.CaseDescription",
        engagement_type: "capo_security_ir.types.engagement_type.EngagementType",
        reported_incident_start_date: datetime.datetime,
        impacted_accounts: "capo_security_ir.types.impacted_accounts.ImpactedAccounts",
        watchers: "capo_security_ir.types.watchers.Watchers",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        client_token: Optional[str] = None,
        threat_actor_ip_addresses: Optional[
            "capo_security_ir.types.threat_actor_ip_list.ThreatActorIpList"
        ] = None,
        impacted_services: Optional[
            "capo_security_ir.types.impacted_services_list.ImpactedServicesList"
        ] = None,
        impacted_aws_regions: Optional[
            "capo_security_ir.types.impacted_aws_region_list.ImpactedAwsRegionList"
        ] = None,
        tags: Optional["capo_security_ir.types.tag_map.TagMap"] = None,
    ) -> "capo_security_ir.types.create_case_response.CreateCaseResponse":
        """<p>Creates a new case.</p>

        Args:
            client_token (str, optional): <note> <p>The <code>clientToken</code> field is an idempotency key used to ensure that repeated attempts for a single action will be ignored by the server during retries. A caller supplied unique ID (typically a UUID) should be provided. </p> </note>
            resolver_type (capo_security_ir.types.resolver_type.ResolverType): <p>Required element used in combination with CreateCase to identify the resolver type.</p>
            title (str): <p>Required element used in combination with CreateCase to provide a title for the new case.</p>
            description (str): <p>Required element used in combination with CreateCase</p> <p>to provide a description for the new case.</p>
            engagement_type (capo_security_ir.types.engagement_type.EngagementType): <p>Required element used in combination with CreateCase to provide an engagement type for the new cases. Available engagement types include Security Incident | Investigation </p>
            reported_incident_start_date (datetime.datetime): <p>Required element used in combination with CreateCase to provide an initial start date for the unauthorized activity. </p>
            impacted_accounts (list[str]): <p>Required element used in combination with CreateCase to provide a list of impacted accounts.</p> <note> <p> AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be <code>123123123</code> which is nine digits, and with zero-prepend would be <code>000123123123</code>. Not zero-prepending to 12 digits could result in errors. </p> </note>
            watchers (list[capo_security_ir.types.watcher.Watcher]): <p>Required element used in combination with CreateCase to provide a list of entities to receive notifications for case updates. </p>
            threat_actor_ip_addresses (list[capo_security_ir.types.threat_actor_ip.ThreatActorIp], optional): <p>An optional element used in combination with CreateCase to provide a list of suspicious internet protocol addresses associated with unauthorized activity. </p>
            impacted_services (list[str], optional): <p>An optional element used in combination with CreateCase to provide a list of services impacted.</p>
            impacted_aws_regions (list[capo_security_ir.types.impacted_aws_region.ImpactedAwsRegion], optional): <p>An optional element used in combination with CreateCase to provide a list of impacted regions.</p>
            tags (dict[str, str], optional): <p>An optional element used in combination with CreateCase to add customer specified tags to a case.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke CreateCase

            >>> await client.create_case(resolver_type='Self', title='My sample case', description='Case description', reported_incident_start_date='2023-03-27T15:32:01.789Z', engagement_type='Investigation', watchers=[{'email': 'alice@example.com', 'name': 'Alice', 'jobTitle': 'CEO'}, {'email': 'bob@example.com', 'name': 'Bob', 'jobTitle': 'CFO'}], impacted_accounts=['000000000000', '111111111111'], impacted_services=['Amazon EC2', 'Amazon EKS'], impacted_aws_regions=[{'region': 'ap-southeast-1'}], threat_actor_ip_addresses=[{'ipAddress': '192.168.192.168', 'userAgent': 'Browser'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.create_case_request.CreateCaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.create_case_response.CreateCaseResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.create_case

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.create_case.async_create_case(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_security_ir.types.create_case_request.CreateCaseRequest",
        ) -> dict[str, Any]:
            import capo_security_ir.types.create_case_request

            return capo_security_ir.types.create_case_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCase", redact_input=_redact_input)
        )
        input_: capo_security_ir.types.create_case_request.CreateCaseRequest = {
            "resolver_type": resolver_type,
            "title": title,
            "description": description,
            "engagement_type": engagement_type,
            "reported_incident_start_date": reported_incident_start_date,
            "impacted_accounts": impacted_accounts,
            "watchers": watchers,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if threat_actor_ip_addresses is not None:
            input_["threat_actor_ip_addresses"] = threat_actor_ip_addresses
        if impacted_services is not None:
            input_["impacted_services"] = impacted_services
        if impacted_aws_regions is not None:
            input_["impacted_aws_regions"] = impacted_aws_regions
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_case(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.get_case_response.GetCaseResponse":
        """<p>Returns the attributes of a case.</p>

        Args:
            case_id (str): <p>Required element for GetCase to identify the requested case ID.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetCase

            >>> await client.get_case(case_id='8403556009')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.get_case_request.GetCaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.get_case_response.GetCaseResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.get_case

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.get_case.async_get_case(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_security_ir.types.get_case_response.GetCaseResponse",
        ) -> dict[str, Any]:
            import capo_security_ir.types.get_case_response

            return capo_security_ir.types.get_case_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCase", redact_output=_redact_output)
        )
        input_: capo_security_ir.types.get_case_request.GetCaseRequest = {
            "case_id": case_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_case(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        title: Optional["capo_security_ir.types.case_title.CaseTitle"] = None,
        description: Optional[
            "capo_security_ir.types.case_description.CaseDescription"
        ] = None,
        reported_incident_start_date: Optional[datetime.datetime] = None,
        actual_incident_start_date: Optional[datetime.datetime] = None,
        engagement_type: Optional[
            "capo_security_ir.types.engagement_type.EngagementType"
        ] = None,
        watchers_to_add: Optional["capo_security_ir.types.watchers.Watchers"] = None,
        watchers_to_delete: Optional["capo_security_ir.types.watchers.Watchers"] = None,
        threat_actor_ip_addresses_to_add: Optional[
            "capo_security_ir.types.threat_actor_ip_list.ThreatActorIpList"
        ] = None,
        threat_actor_ip_addresses_to_delete: Optional[
            "capo_security_ir.types.threat_actor_ip_list.ThreatActorIpList"
        ] = None,
        impacted_services_to_add: Optional[
            "capo_security_ir.types.impacted_services_list.ImpactedServicesList"
        ] = None,
        impacted_services_to_delete: Optional[
            "capo_security_ir.types.impacted_services_list.ImpactedServicesList"
        ] = None,
        impacted_aws_regions_to_add: Optional[
            "capo_security_ir.types.impacted_aws_region_list.ImpactedAwsRegionList"
        ] = None,
        impacted_aws_regions_to_delete: Optional[
            "capo_security_ir.types.impacted_aws_region_list.ImpactedAwsRegionList"
        ] = None,
        impacted_accounts_to_add: Optional[
            "capo_security_ir.types.impacted_accounts.ImpactedAccounts"
        ] = None,
        impacted_accounts_to_delete: Optional[
            "capo_security_ir.types.impacted_accounts.ImpactedAccounts"
        ] = None,
        case_metadata: Optional[
            "capo_security_ir.types.case_metadata.CaseMetadata"
        ] = None,
    ) -> "capo_security_ir.types.update_case_response.UpdateCaseResponse":
        """<p>Updates an existing case.</p>

        Args:
            case_id (str): <p>Required element for UpdateCase to identify the case ID for updates.</p>
            title (str, optional): <p>Optional element for UpdateCase to provide content for the title field.</p>
            description (str, optional): <p>Optional element for UpdateCase to provide content for the description field.</p>
            reported_incident_start_date (datetime.datetime, optional): <p>Optional element for UpdateCase to provide content for the customer reported incident start date field. </p>
            actual_incident_start_date (datetime.datetime, optional): <p>Optional element for UpdateCase to provide content for the incident start date field.</p>
            engagement_type (capo_security_ir.types.engagement_type.EngagementType, optional): <p>Optional element for UpdateCase to provide content for the engagement type field. <code>Available engagement types include Security Incident | Investigation</code>. </p>
            watchers_to_add (list[capo_security_ir.types.watcher.Watcher], optional): <p>Optional element for UpdateCase to provide content to add additional watchers to a case.</p>
            watchers_to_delete (list[capo_security_ir.types.watcher.Watcher], optional): <p>Optional element for UpdateCase to provide content to remove existing watchers from a case.</p>
            threat_actor_ip_addresses_to_add (list[capo_security_ir.types.threat_actor_ip.ThreatActorIp], optional): <p>Optional element for UpdateCase to provide content to add additional suspicious IP addresses related to a case. </p>
            threat_actor_ip_addresses_to_delete (list[capo_security_ir.types.threat_actor_ip.ThreatActorIp], optional): <p>Optional element for UpdateCase to provide content to remove suspicious IP addresses from a case.</p>
            impacted_services_to_add (list[str], optional): <p>Optional element for UpdateCase to provide content to add services impacted.</p>
            impacted_services_to_delete (list[str], optional): <p>Optional element for UpdateCase to provide content to remove services impacted.</p>
            impacted_aws_regions_to_add (list[capo_security_ir.types.impacted_aws_region.ImpactedAwsRegion], optional): <p>Optional element for UpdateCase to provide content to add regions impacted.</p>
            impacted_aws_regions_to_delete (list[capo_security_ir.types.impacted_aws_region.ImpactedAwsRegion], optional): <p>Optional element for UpdateCase to provide content to remove regions impacted.</p>
            impacted_accounts_to_add (list[str], optional): <p>Optional element for UpdateCase to provide content to add accounts impacted.</p> <note> <p> AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be <code>123123123</code> which is nine digits, and with zero-prepend would be <code>000123123123</code>. Not zero-prepending to 12 digits could result in errors. </p> </note>
            impacted_accounts_to_delete (list[str], optional): <p>Optional element for UpdateCase to provide content to add accounts impacted.</p> <note> <p> AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be <code>123123123</code> which is nine digits, and with zero-prepend would be <code>000123123123</code>. Not zero-prepending to 12 digits could result in errors. </p> </note>
            case_metadata (list[capo_security_ir.types.case_metadata_entry.CaseMetadataEntry], optional): <p>Metadata entries to update for the case. This allows you to modify custom key-value pairs associated with the case for organizational and tracking purposes.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke UpdateCase

            >>> await client.update_case(case_id='8403556009', title='My sample case', description='Case description', reported_incident_start_date='2023-03-27T15:32:01.789Z', actual_incident_start_date='2023-03-25T15:32:01.789Z', engagement_type='Investigation', watchers_to_add=[{'email': 'Sam@example.com', 'name': 'Same', 'jobTitle': 'CEO'}], watchers_to_delete=[{'email': 'bob@example.com', 'name': 'Bob', 'jobTitle': 'CFO'}], threat_actor_ip_addresses_to_add=[{'ipAddress': '190.160.190.160', 'userAgent': 'Browser'}], threat_actor_ip_addresses_to_delete=[{'ipAddress': '192.168.192.168', 'userAgent': 'Browser'}], impacted_services_to_add=['Amazon EC2'], impacted_services_to_delete=['Amazon EKS'], impacted_aws_regions_to_add=[{'region': 'ap-southeast-1'}], impacted_aws_regions_to_delete=[{'region': 'us-east-1'}], impacted_accounts_to_add=['000000000000'], impacted_accounts_to_delete=['111111111111'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.update_case_request.UpdateCaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.update_case_response.UpdateCaseResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.update_case

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.update_case.async_update_case(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_security_ir.types.update_case_request.UpdateCaseRequest",
        ) -> dict[str, Any]:
            import capo_security_ir.types.update_case_request

            return capo_security_ir.types.update_case_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateCase", redact_input=_redact_input)
        )
        input_: capo_security_ir.types.update_case_request.UpdateCaseRequest = {
            "case_id": case_id
        }
        if title is not None:
            input_["title"] = title
        if description is not None:
            input_["description"] = description
        if reported_incident_start_date is not None:
            input_["reported_incident_start_date"] = reported_incident_start_date
        if actual_incident_start_date is not None:
            input_["actual_incident_start_date"] = actual_incident_start_date
        if engagement_type is not None:
            input_["engagement_type"] = engagement_type
        if watchers_to_add is not None:
            input_["watchers_to_add"] = watchers_to_add
        if watchers_to_delete is not None:
            input_["watchers_to_delete"] = watchers_to_delete
        if threat_actor_ip_addresses_to_add is not None:
            input_["threat_actor_ip_addresses_to_add"] = (
                threat_actor_ip_addresses_to_add
            )
        if threat_actor_ip_addresses_to_delete is not None:
            input_["threat_actor_ip_addresses_to_delete"] = (
                threat_actor_ip_addresses_to_delete
            )
        if impacted_services_to_add is not None:
            input_["impacted_services_to_add"] = impacted_services_to_add
        if impacted_services_to_delete is not None:
            input_["impacted_services_to_delete"] = impacted_services_to_delete
        if impacted_aws_regions_to_add is not None:
            input_["impacted_aws_regions_to_add"] = impacted_aws_regions_to_add
        if impacted_aws_regions_to_delete is not None:
            input_["impacted_aws_regions_to_delete"] = impacted_aws_regions_to_delete
        if impacted_accounts_to_add is not None:
            input_["impacted_accounts_to_add"] = impacted_accounts_to_add
        if impacted_accounts_to_delete is not None:
            input_["impacted_accounts_to_delete"] = impacted_accounts_to_delete
        if case_metadata is not None:
            input_["case_metadata"] = case_metadata

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_cases(
        self,
        *,
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_security_ir.types.list_cases_response.ListCasesResponse":
        """<p>Lists all cases the requester has access to.</p>

        Args:
            next_token (str, optional): <p>An optional string that, if supplied, must be copied from the output of a previous call to ListCases. When provided in this manner, the API fetches the next page of results. </p>
            max_results (int, optional): <p>Optional element for ListCases to limit the number of responses.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListCases

            >>> await client.list_cases(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.list_cases_request.ListCasesRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.list_cases_response.ListCasesResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.list_cases

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.list_cases.async_list_cases(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_security_ir.types.list_cases_response.ListCasesResponse",
        ) -> dict[str, Any]:
            import capo_security_ir.types.list_cases_response

            return capo_security_ir.types.list_cases_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListCases", redact_output=_redact_output),
        )
        input_: capo_security_ir.types.list_cases_request.ListCasesRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_cases(
        self,
        *,
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_security_ir.types.list_cases_item.ListCasesItem]":
        _token = next_token
        while True:
            _response = await self.list_cases(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def close_case(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.close_case_response.CloseCaseResponse":
        """<p>Closes an existing case.</p>

        Args:
            case_id (str): <p>Required element used in combination with CloseCase to identify the case ID to close.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke CloseCase

            >>> await client.close_case(case_id='8403556009')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.close_case_request.CloseCaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.close_case_response.CloseCaseResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.close_case

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.close_case.async_close_case(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CloseCase")
        )
        input_: capo_security_ir.types.close_case_request.CloseCaseRequest = {
            "case_id": case_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_case_comment(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        body: "capo_security_ir.types.comment_body.CommentBody",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        client_token: Optional[str] = None,
    ) -> (
        "capo_security_ir.types.create_case_comment_response.CreateCaseCommentResponse"
    ):
        """<p>Adds a comment to an existing case.</p>

        Args:
            case_id (str): <p>Required element used in combination with CreateCaseComment to specify a case ID.</p>
            client_token (str, optional): <note> <p>The <code>clientToken</code> field is an idempotency key used to ensure that repeated attempts for a single action will be ignored by the server during retries. A caller supplied unique ID (typically a UUID) should be provided. </p> </note>
            body (str): <p>Required element used in combination with CreateCaseComment to add content for the new comment.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke CreateCaseComment

            >>> await client.create_case_comment(case_id='8403556009', body='Case comment body.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.create_case_comment_request.CreateCaseCommentRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.create_case_comment_response.CreateCaseCommentResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.create_case_comment

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.create_case_comment.async_create_case_comment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_security_ir.types.create_case_comment_request.CreateCaseCommentRequest",
        ) -> dict[str, Any]:
            import capo_security_ir.types.create_case_comment_request

            return capo_security_ir.types.create_case_comment_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateCaseComment", redact_input=_redact_input),
        )
        input_: capo_security_ir.types.create_case_comment_request.CreateCaseCommentRequest = {
            "case_id": case_id,
            "body": body,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_case_attachment_download_url(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        attachment_id: "capo_security_ir.types.attachment_id.AttachmentId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.get_case_attachment_download_url_response.GetCaseAttachmentDownloadUrlResponse":
        """<p>Returns a Pre-Signed URL for uploading attachments into a case.</p>

        Args:
            case_id (str): <p>Required element for GetCaseAttachmentDownloadUrl to identify the case ID for downloading an attachment from. </p>
            attachment_id (str): <p>Required element for GetCaseAttachmentDownloadUrl to identify the attachment ID for downloading an attachment. </p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetCaseAttachmentDownloadUrl

            >>> await client.get_case_attachment_download_url(case_id='8403556009', attachment_id='3C5A6B89-1DEF-4C2D-A5B6-123456789ABC')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.get_case_attachment_download_url_request.GetCaseAttachmentDownloadUrlRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.get_case_attachment_download_url_response.GetCaseAttachmentDownloadUrlResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.get_case_attachment_download_url

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.get_case_attachment_download_url.async_get_case_attachment_download_url(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_security_ir.types.get_case_attachment_download_url_response.GetCaseAttachmentDownloadUrlResponse",
        ) -> dict[str, Any]:
            import capo_security_ir.types.get_case_attachment_download_url_response

            return capo_security_ir.types.get_case_attachment_download_url_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetCaseAttachmentDownloadUrl", redact_output=_redact_output
            ),
        )
        input_: capo_security_ir.types.get_case_attachment_download_url_request.GetCaseAttachmentDownloadUrlRequest = {
            "case_id": case_id,
            "attachment_id": attachment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_case_attachment_upload_url(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        file_name: "capo_security_ir.types.file_name.FileName",
        content_length: "capo_security_ir.types.content_length.ContentLength",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        client_token: Optional[str] = None,
    ) -> "capo_security_ir.types.get_case_attachment_upload_url_response.GetCaseAttachmentUploadUrlResponse":
        """<p>Uploads an attachment to a case.</p>

        Args:
            case_id (str): <p>Required element for GetCaseAttachmentUploadUrl to identify the case ID for uploading an attachment. </p>
            file_name (str): <p>Required element for GetCaseAttachmentUploadUrl to identify the file name of the attachment to upload. </p>
            content_length (int): <p>Required element for GetCaseAttachmentUploadUrl to identify the size of the file attachment.</p>
            client_token (str, optional): <note> <p>The <code>clientToken</code> field is an idempotency key used to ensure that repeated attempts for a single action will be ignored by the server during retries. A caller supplied unique ID (typically a UUID) should be provided. </p> </note>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetCaseAttachmentUploadUrl

            >>> await client.get_case_attachment_upload_url(case_id='8403556009', file_name='TestFileName', content_length=1500)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.get_case_attachment_upload_url_request.GetCaseAttachmentUploadUrlRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.get_case_attachment_upload_url_response.GetCaseAttachmentUploadUrlResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.get_case_attachment_upload_url

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.get_case_attachment_upload_url.async_get_case_attachment_upload_url(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_security_ir.types.get_case_attachment_upload_url_request.GetCaseAttachmentUploadUrlRequest",
        ) -> dict[str, Any]:
            import capo_security_ir.types.get_case_attachment_upload_url_request

            return capo_security_ir.types.get_case_attachment_upload_url_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_security_ir.types.get_case_attachment_upload_url_response.GetCaseAttachmentUploadUrlResponse",
        ) -> dict[str, Any]:
            import capo_security_ir.types.get_case_attachment_upload_url_response

            return capo_security_ir.types.get_case_attachment_upload_url_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetCaseAttachmentUploadUrl",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_security_ir.types.get_case_attachment_upload_url_request.GetCaseAttachmentUploadUrlRequest = {
            "case_id": case_id,
            "file_name": file_name,
            "content_length": content_length,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_case_edits(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_security_ir.types.list_case_edits_response.ListCaseEditsResponse":
        """<p>Views the case history for edits made to a designated case.</p>

        Args:
            next_token (str, optional): <p>An optional string that, if supplied, must be copied from the output of a previous call to ListCaseEdits. When provided in this manner, the API fetches the next page of results. </p>
            max_results (int, optional): <p>Optional element to identify how many results to obtain. There is a maximum value of 25.</p>
            case_id (str): <p>Required element used with ListCaseEdits to identify the case to query.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListCaseEdits

            >>> await client.list_case_edits(case_id='8403556009')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.list_case_edits_request.ListCaseEditsRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.list_case_edits_response.ListCaseEditsResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.list_case_edits

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.list_case_edits.async_list_case_edits(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCaseEdits")
        )
        input_: capo_security_ir.types.list_case_edits_request.ListCaseEditsRequest = {
            "case_id": case_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_case_edits(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_security_ir.types.case_edit_item.CaseEditItem]":
        _token = next_token
        while True:
            _response = await self.list_case_edits(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                case_id=case_id,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_comments(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_security_ir.types.list_comments_response.ListCommentsResponse":
        """<p>Returns comments for a designated case.</p>

        Args:
            next_token (str, optional): <p>An optional string that, if supplied, must be copied from the output of a previous call to ListComments. When provided in this manner, the API fetches the next page of results. </p>
            max_results (int, optional): <p>Optional element for ListComments to limit the number of responses.</p>
            case_id (str): <p>Required element for ListComments to designate the case to query.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListComments

            >>> await client.list_comments(case_id='8403556009')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.list_comments_request.ListCommentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.list_comments_response.ListCommentsResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.list_comments

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.list_comments.async_list_comments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_security_ir.types.list_comments_response.ListCommentsResponse",
        ) -> dict[str, Any]:
            import capo_security_ir.types.list_comments_response

            return capo_security_ir.types.list_comments_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListComments", redact_output=_redact_output),
        )
        input_: capo_security_ir.types.list_comments_request.ListCommentsRequest = {
            "case_id": case_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_comments(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_security_ir.types.list_comments_item.ListCommentsItem]":
        _token = next_token
        while True:
            _response = await self.list_comments(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                case_id=case_id,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_investigations(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> (
        "capo_security_ir.types.list_investigations_response.ListInvestigationsResponse"
    ):
        """<p>Lists all investigations associated with cases that the requester has access to. Investigations are performed by agents to analyze and respond to security incidents.</p>

        Args:
            next_token (str, optional): <p>An optional string that, if supplied, must be copied from the output of a previous call to ListInvestigations. When provided in this manner, the API fetches the next page of results.</p>
            max_results (int, optional): <p>Optional element for ListInvestigations to limit the number of responses.</p>
            case_id (str): <p>Required element that specifies the unique identifier of the case for which to list investigations.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListInvestigations with feedback examples

            >>> await client.list_investigations(case_id='8403556009', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.list_investigations_request.ListInvestigationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.list_investigations_response.ListInvestigationsResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.list_investigations

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.list_investigations.async_list_investigations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListInvestigations")
        )
        input_: capo_security_ir.types.list_investigations_request.ListInvestigationsRequest = {
            "case_id": case_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_investigations(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> (
        "AsyncIterator[capo_security_ir.types.investigation_action.InvestigationAction]"
    ):
        _token = next_token
        while True:
            _response = await self.list_investigations(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                case_id=case_id,
            )
            _page = _resolve_path(_response, ("investigation_actions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def send_feedback(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        result_id: "capo_security_ir.types.result_id.ResultId",
        usefulness: "capo_security_ir.types.usefulness_rating.UsefulnessRating",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        comment: Optional[
            "capo_security_ir.types.feedback_comment.FeedbackComment"
        ] = None,
    ) -> "capo_security_ir.types.send_feedback_response.SendFeedbackResponse":
        """<p>Submits feedback about an investigation action or result. This operation allows users to provide usefulness ratings and comments to help improve the quality of investigation recommendations and actions.</p>

        Args:
            case_id (str): <p>Required element that specifies the unique identifier of the case for which to submit feedback.</p>
            result_id (str): <p>The unique identifier of the investigation result or action for which feedback is being provided.</p>
            usefulness (capo_security_ir.types.usefulness_rating.UsefulnessRating): <p>A rating indicating how useful the investigation result or action was. This helps improve future recommendations and investigation quality.</p>
            comment (str, optional): <p>Optional text feedback providing additional context or details about the usefulness rating. This can include specific suggestions for improvement or explanations of the rating.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Send positive feedback for investigation result

            >>> await client.send_feedback(case_id='8403556009', result_id='inv-polkjhyuty', usefulness='USEFUL', comment='The CloudTrail analysis was very helpful in identifying the root cause of the security incident.')
            Send negative feedback with detailed comment

            >>> await client.send_feedback(case_id='8403556009', result_id='inv-irutjfhgjk', usefulness='NOT_USEFUL', comment="The investigation results were too generic and didn't provide actionable insights for our specific incident.")
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.send_feedback_request.SendFeedbackRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.send_feedback_response.SendFeedbackResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.send_feedback

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.send_feedback.async_send_feedback(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SendFeedback")
        )
        input_: capo_security_ir.types.send_feedback_request.SendFeedbackRequest = {
            "case_id": case_id,
            "result_id": result_id,
            "usefulness": usefulness,
        }
        if comment is not None:
            input_["comment"] = comment

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_case_comment(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        comment_id: "capo_security_ir.types.comment_id.CommentId",
        body: "capo_security_ir.types.comment_body.CommentBody",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> (
        "capo_security_ir.types.update_case_comment_response.UpdateCaseCommentResponse"
    ):
        """<p>Updates an existing case comment.</p>

        Args:
            case_id (str): <p>Required element for UpdateCaseComment to identify the case ID containing the comment to be updated. </p>
            comment_id (str): <p>Required element for UpdateCaseComment to identify the case ID to be updated.</p>
            body (str): <p>Required element for UpdateCaseComment to identify the content for the comment to be updated.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke UpdateCaseComment

            >>> await client.update_case_comment(case_id='8403556009', comment_id='000000', body='Updated case comment.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.update_case_comment_request.UpdateCaseCommentRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.update_case_comment_response.UpdateCaseCommentResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.update_case_comment

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.update_case_comment.async_update_case_comment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_security_ir.types.update_case_comment_request.UpdateCaseCommentRequest",
        ) -> dict[str, Any]:
            import capo_security_ir.types.update_case_comment_request

            return capo_security_ir.types.update_case_comment_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_security_ir.types.update_case_comment_response.UpdateCaseCommentResponse",
        ) -> dict[str, Any]:
            import capo_security_ir.types.update_case_comment_response

            return (
                capo_security_ir.types.update_case_comment_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateCaseComment",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_security_ir.types.update_case_comment_request.UpdateCaseCommentRequest = {
            "case_id": case_id,
            "comment_id": comment_id,
            "body": body,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_case_status(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        case_status: "capo_security_ir.types.self_managed_case_status.SelfManagedCaseStatus",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.update_case_status_response.UpdateCaseStatusResponse":
        """<p>Updates the state transitions for a designated cases.</p> <p> <b>Self-managed</b>: the following states are available for self-managed cases. </p> <ul> <li> <p>Submitted → Detection and Analysis</p> </li> <li> <p>Submitted → Post-incident Activities</p> </li> <li> <p>Submitted → Containment, Eradication, and Recovery</p> </li> <li> <p>Detection and Analysis → Containment, Eradication, and Recovery</p> </li> <li> <p>Detection and Analysis → Post-incident Activities</p> </li> <li> <p>Containment, Eradication, and Recovery → Detection and Analysis</p> </li> <li> <p>Containment, Eradication, and Recovery → Post-incident Activities</p> </li> <li> <p>Post-incident Activities → Containment, Eradication, and Recovery</p> </li> <li> <p>Post-incident Activities → Detection and Analysis</p> </li> <li> <p>Any → Closed</p> </li> </ul> <p> <b>AWS supported</b>: You must use the <code>CloseCase</code> API to close. </p>

        Args:
            case_id (str): <p>Required element for UpdateCaseStatus to identify the case to update.</p>
            case_status (capo_security_ir.types.self_managed_case_status.SelfManagedCaseStatus): <p>Required element for UpdateCaseStatus to identify the status for a case. Options include <code>Submitted | Detection and Analysis | Containment, Eradication and Recovery | Post-incident Activities</code>. </p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke UpdateCaseStatus

            >>> await client.update_case_status(case_id='8403556009', case_status='Post-incident Activities')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.update_case_status_request.UpdateCaseStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.update_case_status_response.UpdateCaseStatusResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.update_case_status

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.update_case_status.async_update_case_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateCaseStatus")
        )
        input_: capo_security_ir.types.update_case_status_request.UpdateCaseStatusRequest = {
            "case_id": case_id,
            "case_status": case_status,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_resolver_type(
        self,
        *,
        case_id: "capo_security_ir.types.case_id.CaseId",
        resolver_type: "capo_security_ir.types.resolver_type.ResolverType",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.update_resolver_type_response.UpdateResolverTypeResponse":
        """<p>Updates the resolver type for a case.</p> <important> <p>This operation only supports changing a case from Self-managed to AWS-supported resolution. Once a case is changed to AWS-supported, it cannot be changed back to Self-managed.</p> </important>

        Args:
            case_id (str): <p>Required element for UpdateResolverType to identify the case to update.</p>
            resolver_type (capo_security_ir.types.resolver_type.ResolverType): <p>Required element for UpdateResolverType to identify the new resolver.</p> <p>Valid values are <code>AWS</code> (for AWS-supported) or <code>Self</code> (for Self-managed). Note that you can only transition from Self-managed to AWS-supported. Attempting to change an AWS-supported case to Self-managed will result in an error.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke UpdateResolverType

            >>> await client.update_resolver_type(case_id='8403556009', resolver_type='AWS')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.update_resolver_type_request.UpdateResolverTypeRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.update_resolver_type_response.UpdateResolverTypeResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.update_resolver_type

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.update_resolver_type.async_update_resolver_type(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateResolverType")
        )
        input_: capo_security_ir.types.update_resolver_type_request.UpdateResolverTypeRequest = {
            "case_id": case_id,
            "resolver_type": resolver_type,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_membership(
        self,
        *,
        membership_name: "capo_security_ir.types.membership_name.MembershipName",
        incident_response_team: "capo_security_ir.types.incident_response_team.IncidentResponseTeam",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        client_token: Optional[str] = None,
        opt_in_features: Optional[
            "capo_security_ir.types.opt_in_features.OptInFeatures"
        ] = None,
        tags: Optional["capo_security_ir.types.tag_map.TagMap"] = None,
        cover_entire_organization: Optional[bool] = None,
    ) -> "capo_security_ir.types.create_membership_response.CreateMembershipResponse":
        """<p>Creates a new membership.</p>

        Args:
            client_token (str, optional): <note> <p>The <code>clientToken</code> field is an idempotency key used to ensure that repeated attempts for a single action will be ignored by the server during retries. A caller supplied unique ID (typically a UUID) should be provided. </p> </note>
            membership_name (str): <p>Required element used in combination with CreateMembership to create a name for the membership.</p>
            incident_response_team (list[capo_security_ir.types.incident_responder.IncidentResponder]): <p>Required element used in combination with CreateMembership to add customer incident response team members and trusted partners to the membership. </p>
            opt_in_features (list[capo_security_ir.types.opt_in_feature.OptInFeature], optional): <p>A list of optional features to enable for the membership. These features provide additional capabilities beyond the standard membership functionality.</p>
            tags (dict[str, str], optional): <p>Optional element for customer configured tags.</p>
            cover_entire_organization (bool, optional): <p>The <code>coverEntireOrganization</code> parameter is a boolean flag that determines whether the membership should be applied to the entire Amazon Web Services Organization. When set to true, the membership will be created for all accounts within the organization. When set to false, the membership will only be created for specified accounts. </p> <p>This parameter is optional. If not specified, the default value is false.</p> <ul> <li> <p>If set to <i>true</i>: The membership will automatically include all existing and future accounts in the Amazon Web Services Organization. </p> </li> <li> <p>If set to <i>false</i>: The membership will only apply to explicitly specified accounts. </p> </li> </ul>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke CreateMembership

            >>> await client.create_membership(membership_name='Example Membership Name.', incident_response_team=[{'name': 'Bob Jones', 'jobTitle': 'Security Responder', 'email': 'bob.jones@gmail.com'}, {'email': 'alice@example.com', 'name': 'Alice', 'jobTitle': 'CEO'}], opt_in_features=[{'featureName': 'Triage', 'isEnabled': True}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.create_membership_request.CreateMembershipRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.create_membership_response.CreateMembershipResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.create_membership

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.create_membership.async_create_membership(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_security_ir.types.create_membership_request.CreateMembershipRequest",
        ) -> dict[str, Any]:
            import capo_security_ir.types.create_membership_request

            return capo_security_ir.types.create_membership_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateMembership", redact_input=_redact_input),
        )
        input_: capo_security_ir.types.create_membership_request.CreateMembershipRequest = {
            "membership_name": membership_name,
            "incident_response_team": incident_response_team,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if opt_in_features is not None:
            input_["opt_in_features"] = opt_in_features
        if tags is not None:
            input_["tags"] = tags
        if cover_entire_organization is not None:
            input_["cover_entire_organization"] = cover_entire_organization

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_membership(
        self,
        *,
        membership_id: "capo_security_ir.types.membership_id.MembershipId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.get_membership_response.GetMembershipResponse":
        """<p>Returns the attributes of a membership.</p>

        Args:
            membership_id (str): <p>Required element for GetMembership to identify the membership ID to query.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetMembership

            >>> await client.get_membership(membership_id='m-abcd1234efgh')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.get_membership_request.GetMembershipRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.get_membership_response.GetMembershipResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.get_membership

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.get_membership.async_get_membership(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_security_ir.types.get_membership_response.GetMembershipResponse",
        ) -> dict[str, Any]:
            import capo_security_ir.types.get_membership_response

            return capo_security_ir.types.get_membership_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetMembership", redact_output=_redact_output),
        )
        input_: capo_security_ir.types.get_membership_request.GetMembershipRequest = {
            "membership_id": membership_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_membership(
        self,
        *,
        membership_id: "capo_security_ir.types.membership_id.MembershipId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        membership_name: Optional[
            "capo_security_ir.types.membership_name.MembershipName"
        ] = None,
        incident_response_team: Optional[
            "capo_security_ir.types.incident_response_team.IncidentResponseTeam"
        ] = None,
        opt_in_features: Optional[
            "capo_security_ir.types.opt_in_features.OptInFeatures"
        ] = None,
        membership_accounts_configurations_update: Optional[
            "capo_security_ir.types.membership_accounts_configurations_update.MembershipAccountsConfigurationsUpdate"
        ] = None,
        undo_membership_cancellation: Optional[bool] = None,
    ) -> "capo_security_ir.types.update_membership_response.UpdateMembershipResponse":
        """<p>Updates membership configuration.</p>

        Args:
            membership_id (str): <p>Required element for UpdateMembership to identify the membership to update.</p>
            membership_name (str, optional): <p>Optional element for UpdateMembership to update the membership name.</p>
            incident_response_team (list[capo_security_ir.types.incident_responder.IncidentResponder], optional): <p>Optional element for UpdateMembership to update the membership name.</p>
            opt_in_features (list[capo_security_ir.types.opt_in_feature.OptInFeature], optional): <p>Optional element for UpdateMembership to enable or disable opt-in features for the service.</p>
            membership_accounts_configurations_update (capo_security_ir.types.membership_accounts_configurations_update.MembershipAccountsConfigurationsUpdate, optional): <p>The <code>membershipAccountsConfigurationsUpdate</code> field in the <code>UpdateMembershipRequest</code> structure allows you to update the configuration settings for accounts within a membership. </p> <p>This field is optional and contains a structure of type <code>MembershipAccountsConfigurationsUpdate </code> that specifies the updated account configurations for the membership. </p>
            undo_membership_cancellation (bool, optional): <p>When set to true, reverses a previous membership cancellation and restores the membership to active status.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke UpdateMembership

            >>> await client.update_membership(membership_id='m-abcd1234efgh', membership_name='New membership name', incident_response_team=[{'name': 'Bob Jones', 'jobTitle': 'Security Responder', 'email': 'bob.jones@gmail.com'}, {'email': 'alice@example.com', 'name': 'Alice', 'jobTitle': 'CEO'}], opt_in_features=[{'featureName': 'Triage', 'isEnabled': True}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.update_membership_request.UpdateMembershipRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.update_membership_response.UpdateMembershipResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.update_membership

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.update_membership.async_update_membership(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_security_ir.types.update_membership_request.UpdateMembershipRequest",
        ) -> dict[str, Any]:
            import capo_security_ir.types.update_membership_request

            return capo_security_ir.types.update_membership_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateMembership", redact_input=_redact_input),
        )
        input_: capo_security_ir.types.update_membership_request.UpdateMembershipRequest = {
            "membership_id": membership_id
        }
        if membership_name is not None:
            input_["membership_name"] = membership_name
        if incident_response_team is not None:
            input_["incident_response_team"] = incident_response_team
        if opt_in_features is not None:
            input_["opt_in_features"] = opt_in_features
        if membership_accounts_configurations_update is not None:
            input_["membership_accounts_configurations_update"] = (
                membership_accounts_configurations_update
            )
        if undo_membership_cancellation is not None:
            input_["undo_membership_cancellation"] = undo_membership_cancellation

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_memberships(
        self,
        *,
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_security_ir.types.list_memberships_response.ListMembershipsResponse":
        """<p>Returns the memberships that the calling principal can access.</p>

        Args:
            next_token (str, optional): <p>An optional string that, if supplied, must be copied from the output of a previous call to ListMemberships. When provided in this manner, the API fetches the next page of results. </p>
            max_results (int, optional): <p>Request element for ListMemberships to limit the number of responses.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListMemberships

            >>> await client.list_memberships(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.list_memberships_request.ListMembershipsRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.list_memberships_response.ListMembershipsResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.list_memberships

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.list_memberships.async_list_memberships(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListMemberships")
        )
        input_: capo_security_ir.types.list_memberships_request.ListMembershipsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_memberships(
        self,
        *,
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> (
        "AsyncIterator[capo_security_ir.types.list_membership_item.ListMembershipItem]"
    ):
        _token = next_token
        while True:
            _response = await self.list_memberships(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def batch_get_member_account_details(
        self,
        *,
        membership_id: "capo_security_ir.types.membership_id.MembershipId",
        account_ids: "capo_security_ir.types.aws_account_ids.AWSAccountIds",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.batch_get_member_account_details_response.BatchGetMemberAccountDetailsResponse":
        """<p>Provides information on whether the supplied account IDs are associated with a membership.</p> <note> <p> AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be <code>123123123</code> which is nine digits, and with zero-prepend would be <code>000123123123</code>. Not zero-prepending to 12 digits could result in errors. </p> </note>

        Args:
            membership_id (str): <p>Required element used in combination with BatchGetMemberAccountDetails to identify the membership ID to query. </p>
            account_ids (list[str]): <p>Optional element to query the membership relationship status to a provided list of account IDs.</p> <note> <p> AWS account ID's may appear less than 12 characters and need to be zero-prepended. An example would be <code>123123123</code> which is nine digits, and with zero-prepend would be <code>000123123123</code>. Not zero-prepending to 12 digits could result in errors. </p> </note>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke BatchGetMemberAccountDetails

            >>> await client.batch_get_member_account_details(membership_id='m-abcd1234efgh', account_ids=['123412341234'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.batch_get_member_account_details_request.BatchGetMemberAccountDetailsRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.batch_get_member_account_details_response.BatchGetMemberAccountDetailsResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.batch_get_member_account_details

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.batch_get_member_account_details.async_batch_get_member_account_details(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetMemberAccountDetails")
        )
        input_: capo_security_ir.types.batch_get_member_account_details_request.BatchGetMemberAccountDetailsRequest = {
            "membership_id": membership_id,
            "account_ids": account_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_membership(
        self,
        *,
        membership_id: "capo_security_ir.types.membership_id.MembershipId",
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> "capo_security_ir.types.cancel_membership_response.CancelMembershipResponse":
        """<p>Cancels an existing membership.</p> <note> <p>When you cancel a membership, it will be closed immediately. You will lose access to all membership features and services right away.</p> </note>

        Args:
            membership_id (str): <p>The unique identifier of the membership to cancel.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke CancelMembership

            >>> await client.cancel_membership(membership_id='m-abcd1234efgh')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.cancel_membership_request.CancelMembershipRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.cancel_membership_response.CancelMembershipResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.cancel_membership

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.cancel_membership.async_cancel_membership(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelMembership")
        )
        input_: capo_security_ir.types.cancel_membership_request.CancelMembershipRequest = {
            "membership_id": membership_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_finding_metrics(
        self,
        *,
        membership_id: "capo_security_ir.types.membership_id.MembershipId",
        start_date: datetime.datetime,
        end_date: datetime.datetime,
        config_overrides: Optional[AsyncSecurityIRClientConfig] = None,
    ) -> (
        "capo_security_ir.types.get_finding_metrics_response.GetFindingMetricsResponse"
    ):
        """<p>Returns finding-lifecycle metrics for a membership over a specified date range. This read-only operation provides aggregate counts that describe how security findings progressed through the finding lifecycle, from ingestion through triage, investigation, and escalation, including false-positive, true-positive, and in-progress counts. The metrics are scoped to a single membership and to a day-aligned UTC date range.</p>

        Args:
            membership_id (str): <p>The unique identifier of the membership to retrieve finding-lifecycle metrics for.</p>
            start_date (datetime.datetime): <p>The start of the date range to retrieve metrics for. This value is the beginning of a day-aligned UTC window and is inclusive.</p>
            end_date (datetime.datetime): <p>The end of the date range to retrieve metrics for. This value is the end of a day-aligned UTC window and is inclusive.</p>

        Raises:
            capo_security_ir.errors.access_denied_exception.AccessDeniedException: <p/>
            capo_security_ir.errors.conflict_exception.ConflictException: <p>Returned when there is a conflict with the current state of the resource.</p> <p>For UpdateResolverType, this error may occur when attempting to change an AWS-supported case to Self-managed, which is not supported.</p>
            capo_security_ir.errors.internal_server_exception.InternalServerException: <p/>
            capo_security_ir.errors.invalid_token_exception.InvalidTokenException: <p/>
            capo_security_ir.errors.resource_not_found_exception.ResourceNotFoundException: <p/>
            capo_security_ir.errors.security_incident_response_not_active_exception.SecurityIncidentResponseNotActiveException: <p/>
            capo_security_ir.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p/>
            capo_security_ir.errors.throttling_exception.ThrottlingException: <p/>
            capo_security_ir.errors.validation_exception.ValidationException: <p>Returned when the request contains invalid parameters.</p> <p>For UpdateResolverType, this error may occur when attempting an unsupported resolver type transition.</p>
            capo_security_ir.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Retrieve finding-lifecycle metrics for a membership

            >>> await client.get_finding_metrics(membership_id='m-a1b2c3d4e5f', start_date='2026-08-01T00:00:00Z', end_date='2026-08-18T00:00:00Z')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_security_ir.types.get_finding_metrics_request.GetFindingMetricsRequest]",
        ) -> AsyncOperationResponse[
            "capo_security_ir.types.get_finding_metrics_response.GetFindingMetricsResponse"
        ]:
            import capo_security_ir._operations.security_incident_response.get_finding_metrics

            (
                output,
                http_response,
            ) = await capo_security_ir._operations.security_incident_response.get_finding_metrics.async_get_finding_metrics(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFindingMetrics")
        )
        input_: capo_security_ir.types.get_finding_metrics_request.GetFindingMetricsRequest = {
            "membership_id": membership_id,
            "start_date": start_date,
            "end_date": end_date,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
