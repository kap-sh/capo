"""Generated from Smithy shape ``com.amazonaws.endusermessaging#EndUserMessaging``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_endusermessaging._auth._signers
import capo_endusermessaging._auth._sigv4
from capo_endusermessaging._async import anysleep
from capo_endusermessaging._auth._identity import Credentials
from capo_endusermessaging._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_endusermessaging._auth._zapros_handler import AuthMiddleware
from capo_endusermessaging._pagination import resolve_path as _resolve_path
from capo_endusermessaging._resources.end_user_messaging.agreement_acceptance_resource import (
    AsyncAgreementAcceptanceResource,
)
from capo_endusermessaging._resources.end_user_messaging.brand_profile_resource import (
    AsyncBrandProfileResource,
)
from capo_endusermessaging._resources.end_user_messaging.notify_code_configuration_resource import (
    AsyncNotifyCodeConfigurationResource,
)
from capo_endusermessaging._services._aws_config import aaws_config
from capo_endusermessaging._services._pipeline import (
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
from capo_endusermessaging._waiters import path_matches
from capo_endusermessaging.errors import (
    ServiceError,
    WaiterFailedError,
    WaiterTimeoutError,
)

if TYPE_CHECKING:
    import capo_endusermessaging.types.acceptance_id_or_arn
    import capo_endusermessaging.types.acceptance_status
    import capo_endusermessaging.types.agreement
    import capo_endusermessaging.types.agreement_acceptance
    import capo_endusermessaging.types.agreement_name
    import capo_endusermessaging.types.agreement_version
    import capo_endusermessaging.types.amazon_resource_name
    import capo_endusermessaging.types.brand_profile_attribute_category
    import capo_endusermessaging.types.brand_profile_attribute_description
    import capo_endusermessaging.types.brand_profile_attribute_input_list
    import capo_endusermessaging.types.brand_profile_attribute_name
    import capo_endusermessaging.types.brand_profile_attribute_summary
    import capo_endusermessaging.types.brand_profile_attribute_value
    import capo_endusermessaging.types.brand_profile_id_or_arn
    import capo_endusermessaging.types.brand_profile_info
    import capo_endusermessaging.types.brand_profile_name
    import capo_endusermessaging.types.channel_parameters
    import capo_endusermessaging.types.client_token
    import capo_endusermessaging.types.code_configuration_parameters
    import capo_endusermessaging.types.configuration_set_name
    import capo_endusermessaging.types.context_map
    import capo_endusermessaging.types.create_agreement_acceptance_input
    import capo_endusermessaging.types.create_agreement_acceptance_output
    import capo_endusermessaging.types.create_brand_profile_attributes_input
    import capo_endusermessaging.types.create_brand_profile_attributes_output
    import capo_endusermessaging.types.create_brand_profile_from_registration_input
    import capo_endusermessaging.types.create_brand_profile_from_registration_output
    import capo_endusermessaging.types.create_brand_profile_input
    import capo_endusermessaging.types.create_brand_profile_output
    import capo_endusermessaging.types.create_notify_code_configuration_input
    import capo_endusermessaging.types.create_notify_code_configuration_output
    import capo_endusermessaging.types.create_registrations_from_brand_profile_input
    import capo_endusermessaging.types.create_registrations_from_brand_profile_output
    import capo_endusermessaging.types.delete_agreement_acceptance_input
    import capo_endusermessaging.types.delete_agreement_acceptance_output
    import capo_endusermessaging.types.delete_brand_profile_attribute_input
    import capo_endusermessaging.types.delete_brand_profile_attribute_output
    import capo_endusermessaging.types.delete_brand_profile_input
    import capo_endusermessaging.types.delete_brand_profile_output
    import capo_endusermessaging.types.delete_notify_code_configuration_input
    import capo_endusermessaging.types.delete_notify_code_configuration_output
    import capo_endusermessaging.types.destination_identity
    import capo_endusermessaging.types.filter_list
    import capo_endusermessaging.types.get_agreement_acceptance_input
    import capo_endusermessaging.types.get_agreement_acceptance_output
    import capo_endusermessaging.types.get_agreement_input
    import capo_endusermessaging.types.get_agreement_output
    import capo_endusermessaging.types.get_brand_profile_attribute_input
    import capo_endusermessaging.types.get_brand_profile_attribute_output
    import capo_endusermessaging.types.get_brand_profile_input
    import capo_endusermessaging.types.get_brand_profile_output
    import capo_endusermessaging.types.get_job_input
    import capo_endusermessaging.types.get_notify_code_configuration_input
    import capo_endusermessaging.types.get_notify_code_configuration_output
    import capo_endusermessaging.types.job
    import capo_endusermessaging.types.job_id
    import capo_endusermessaging.types.job_operation_type
    import capo_endusermessaging.types.job_status
    import capo_endusermessaging.types.job_summary
    import capo_endusermessaging.types.list_agreement_acceptances_input
    import capo_endusermessaging.types.list_agreement_acceptances_output
    import capo_endusermessaging.types.list_agreements_input
    import capo_endusermessaging.types.list_agreements_output
    import capo_endusermessaging.types.list_brand_profile_attributes_input
    import capo_endusermessaging.types.list_brand_profile_attributes_output
    import capo_endusermessaging.types.list_brand_profiles_input
    import capo_endusermessaging.types.list_brand_profiles_output
    import capo_endusermessaging.types.list_jobs_input
    import capo_endusermessaging.types.list_jobs_output
    import capo_endusermessaging.types.list_notify_code_configurations_input
    import capo_endusermessaging.types.list_notify_code_configurations_output
    import capo_endusermessaging.types.list_registrations_from_brand_profile_input
    import capo_endusermessaging.types.list_registrations_from_brand_profile_output
    import capo_endusermessaging.types.list_tags_for_resource_input
    import capo_endusermessaging.types.list_tags_for_resource_output
    import capo_endusermessaging.types.max_results
    import capo_endusermessaging.types.next_token
    import capo_endusermessaging.types.notify_channel
    import capo_endusermessaging.types.notify_code_configuration
    import capo_endusermessaging.types.notify_code_configuration_id_or_arn
    import capo_endusermessaging.types.notify_code_configuration_name
    import capo_endusermessaging.types.on_attribute_conflict
    import capo_endusermessaging.types.origination_identity
    import capo_endusermessaging.types.reference_id
    import capo_endusermessaging.types.registration_association_summary
    import capo_endusermessaging.types.registration_id_list
    import capo_endusermessaging.types.registration_id_or_arn
    import capo_endusermessaging.types.registration_type_list
    import capo_endusermessaging.types.send_notify_code_verification_input
    import capo_endusermessaging.types.send_notify_code_verification_output
    import capo_endusermessaging.types.tag_key_list
    import capo_endusermessaging.types.tag_list
    import capo_endusermessaging.types.tag_resource_input
    import capo_endusermessaging.types.tag_resource_output
    import capo_endusermessaging.types.untag_resource_input
    import capo_endusermessaging.types.untag_resource_output
    import capo_endusermessaging.types.update_agreement_acceptance_input
    import capo_endusermessaging.types.update_agreement_acceptance_output
    import capo_endusermessaging.types.update_brand_profile_attribute_input
    import capo_endusermessaging.types.update_brand_profile_attribute_output
    import capo_endusermessaging.types.update_brand_profile_from_registration_input
    import capo_endusermessaging.types.update_brand_profile_from_registration_output
    import capo_endusermessaging.types.update_brand_profile_input
    import capo_endusermessaging.types.update_brand_profile_output
    import capo_endusermessaging.types.update_channel_parameters
    import capo_endusermessaging.types.update_code_configuration_parameters
    import capo_endusermessaging.types.update_notify_code_configuration_input
    import capo_endusermessaging.types.update_notify_code_configuration_output
    import capo_endusermessaging.types.update_registrations_from_brand_profile_input
    import capo_endusermessaging.types.update_registrations_from_brand_profile_output
    import capo_endusermessaging.types.validate_notify_code_verification_input
    import capo_endusermessaging.types.validate_notify_code_verification_output
    import capo_endusermessaging.types.verification_code


class AsyncEndUserMessagingClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncEndUserMessagingClient:
    """A client for the ``EndUserMessaging`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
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
        region: str | None = None,
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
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
        self._config = AsyncEndUserMessagingClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.agreement_acceptance_resource = AsyncAgreementAcceptanceResource(self)
        self.brand_profile_resource = AsyncBrandProfileResource(self)
        self.notify_code_configuration_resource = AsyncNotifyCodeConfigurationResource(
            self
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncEndUserMessagingClientConfig = config_overrides or {}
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
            region=overrides.get("region", self._config.get("region")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def get_agreement(
        self,
        *,
        agreement_name: "capo_endusermessaging.types.agreement_name.AgreementName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        agreement_version: Optional[
            "capo_endusermessaging.types.agreement_version.AgreementVersion"
        ] = None,
    ) -> "capo_endusermessaging.types.get_agreement_output.GetAgreementOutput":
        """<p>Retrieves an agreement, including a presigned URL for its document. If the agreement name or version doesn't exist, the operation returns a ValidationException. The operation also returns agreements that aren't active, so that you can preview upcoming features.</p>

        Args:
            agreement_name (str): <p>The name of the agreement.</p>
            agreement_version (str, optional): <p>The version of the agreement. The default is the latest version.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_agreement_input.GetAgreementInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.get_agreement_output.GetAgreementOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_agreement

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_agreement.async_get_agreement(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.get_agreement_output.GetAgreementOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_agreement_output

            return capo_endusermessaging.types.get_agreement_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgreement", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.get_agreement_input.GetAgreementInput = {
            "agreement_name": agreement_name
        }
        if agreement_version is not None:
            input_["agreement_version"] = agreement_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_job(
        self,
        *,
        job_id: "capo_endusermessaging.types.job_id.JobId",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.job.Job":
        """<p>Retrieves the current state of an asynchronous job, including its status and any resources that it created or updated.</p>

        Args:
            job_id (str): <p>The unique identifier of the asynchronous job. Use the GetJob operation to check the status of the job and to retrieve its results.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an async job

            >>> await client.get_job(job_id='job-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_job_input.GetJobInput]",
        ) -> AsyncOperationResponse["capo_endusermessaging.types.job.Job"]:
            import capo_endusermessaging._operations.end_user_messaging.get_job

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_job.async_get_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetJob")
        )
        input_: capo_endusermessaging.types.get_job_input.GetJobInput = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_job_success(
        self,
        *,
        job_id: "capo_endusermessaging.types.job_id.JobId",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.job.Job":
        """Wait until an async job reaches the SUCCESS terminal state.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            job_id (str): <p>The unique identifier of the asynchronous job. Use the GetJob operation to check the status of the job and to retrieve its results.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_endusermessaging.types.job.Job | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_job(  # noqa: F841
                    config_overrides=config_overrides, job_id=job_id
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "SUCCESS"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "job_success", "output status stringEquals FAILED (state=failure)"
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("job_success", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def list_agreements(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        filters: Optional["capo_endusermessaging.types.filter_list.FilterList"] = None,
    ) -> "capo_endusermessaging.types.list_agreements_output.ListAgreementsOutput":
        """<p>Retrieves a paginated list of agreements. The response doesn't include the agreementUrl of each agreement. To retrieve the document, use GetAgreement. Use the nextToken parameter to retrieve additional results. You can filter by the agreementName and agreementStatus names.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return for each page. The default and the maximum are 100.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. Specify the nextToken value that a previous response returned.</p>
            filters (list[capo_endusermessaging.types.filter.Filter], optional): <p>The filters to apply to the list. The supported filter names are agreementName and agreementStatus.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_agreements_input.ListAgreementsInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_agreements_output.ListAgreementsOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_agreements

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_agreements.async_list_agreements(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_agreements_output.ListAgreementsOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_agreements_output

            return capo_endusermessaging.types.list_agreements_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAgreements", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.list_agreements_input.ListAgreementsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filters is not None:
            input_["filters"] = filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_agreements(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        filters: Optional["capo_endusermessaging.types.filter_list.FilterList"] = None,
    ) -> "AsyncIterator[capo_endusermessaging.types.agreement.Agreement]":
        _token = next_token
        while True:
            _response = await self.list_agreements(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                filters=filters,
            )
            _page = _resolve_path(_response, ("agreements",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_jobs(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        status: Optional["capo_endusermessaging.types.job_status.JobStatus"] = None,
        brand_profile_id: Optional[
            "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn"
        ] = None,
        operation_type: Optional[
            "capo_endusermessaging.types.job_operation_type.JobOperationType"
        ] = None,
    ) -> "capo_endusermessaging.types.list_jobs_output.ListJobsOutput":
        """<p>Retrieves a paginated list of the asynchronous jobs in your account. You can filter the results by status, brand profile, or operation type.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>
            status (capo_endusermessaging.types.job_status.JobStatus, optional): <p>Filters the results to jobs that have the specified status.</p>
            brand_profile_id (str, optional): <p>Filters the results to jobs for the specified brand profile.</p>
            operation_type (str, optional): <p>Filters the results to jobs of the specified operation type.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List async jobs

            >>> await client.list_jobs(max_results=10, status='SUCCESS')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_jobs_input.ListJobsInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_jobs_output.ListJobsOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_jobs

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_jobs.async_list_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListJobs")
        )
        input_: capo_endusermessaging.types.list_jobs_input.ListJobsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if status is not None:
            input_["status"] = status
        if brand_profile_id is not None:
            input_["brand_profile_id"] = brand_profile_id
        if operation_type is not None:
            input_["operation_type"] = operation_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_jobs(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        status: Optional["capo_endusermessaging.types.job_status.JobStatus"] = None,
        brand_profile_id: Optional[
            "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn"
        ] = None,
        operation_type: Optional[
            "capo_endusermessaging.types.job_operation_type.JobOperationType"
        ] = None,
    ) -> "AsyncIterator[capo_endusermessaging.types.job_summary.JobSummary]":
        _token = next_token
        while True:
            _response = await self.list_jobs(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                status=status,
                brand_profile_id=brand_profile_id,
                operation_type=operation_type,
            )
            _page = _resolve_path(_response, ("jobs",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_endusermessaging.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """<p>Retrieves the tags that are associated with a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List tags on a resource

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:end-user-messaging:us-east-1:123456789012:brand-profile/bp-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_endusermessaging.types.list_tags_for_resource_input.ListTagsForResourceInput = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def send_notify_code_verification(
        self,
        *,
        channel: "capo_endusermessaging.types.notify_channel.NotifyChannel",
        destination_identity: "capo_endusermessaging.types.destination_identity.DestinationIdentity",
        origination_identity: "capo_endusermessaging.types.origination_identity.OriginationIdentity",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        notify_code_configuration: Optional[
            "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn"
        ] = None,
        override_channel_parameters: Optional[
            "capo_endusermessaging.types.channel_parameters.ChannelParameters"
        ] = None,
        override_code_configuration_parameters: Optional[
            "capo_endusermessaging.types.code_configuration_parameters.CodeConfigurationParameters"
        ] = None,
        configuration_set_name: Optional[
            "capo_endusermessaging.types.configuration_set_name.ConfigurationSetName"
        ] = None,
        context: Optional["capo_endusermessaging.types.context_map.ContextMap"] = None,
        reference_id: Optional[
            "capo_endusermessaging.types.reference_id.ReferenceId"
        ] = None,
    ) -> "capo_endusermessaging.types.send_notify_code_verification_output.SendNotifyCodeVerificationOutput":
        """<p>Generates a one-time passcode and delivers it to a recipient over the requested channel. The passcode policy is captured from the referenced notify code configuration at the time of the request, so later updates to the configuration do not affect verifications that are already in progress.</p>

        Args:
            channel (capo_endusermessaging.types.notify_channel.NotifyChannel): <p>The channel used to deliver the one-time passcode to the recipient.</p>
            destination_identity (str): <p>The recipient identifier. For the TEXT and VOICE channels, specify an E.164 phone number. For the WhatsApp channel, specify a WhatsApp address.</p>
            origination_identity (str): <p>The identity used to send the message, such as a phone number, sender ID, or pool that is owned by your account.</p>
            notify_code_configuration (str, optional): <p>The identifier or Amazon Resource Name (ARN) of the notify code configuration that supplies the passcode policy and template defaults. When you do not specify a configuration, you must supply the template in the request.</p>
            override_channel_parameters (capo_endusermessaging.types.channel_parameters.ChannelParameters, optional): <p>The channel-specific parameters used to render and deliver the one-time passcode for this request. The route that is derived from the channel and the origination identity selects the matching channel. When you do not specify channel parameters, the service uses the parameters from the referenced notify code configuration.</p>
            override_code_configuration_parameters (capo_endusermessaging.types.code_configuration_parameters.CodeConfigurationParameters, optional): <p>The per-send overrides for the passcode policy parameters, including the code type, length, validity period, and maximum number of attempts. These values override the values from the referenced notify code configuration. When you do not specify a value, the value from the configuration is used, and if neither is set, the service default applies.</p>
            configuration_set_name (str, optional): <p>The name of the configuration set used to control how delivery events for the message are handled.</p>
            context (dict[str, str], optional): <p>A map of custom key and value pairs that are propagated to the delivery events for this verification.</p>
            reference_id (str, optional): <p>A caller-supplied reference identifier that binds a send request to a later validate request. Specify the same value in both requests.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Send a one-time passcode over SMS

            >>> await client.send_notify_code_verification(channel='TEXT', destination_identity='+14255550100', origination_identity='arn:aws:sms-voice:us-east-1:123456789012:phone-number/pn-abc123', notify_code_configuration='ncc-abc12345678901234', reference_id='signup-flow-42')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.send_notify_code_verification_input.SendNotifyCodeVerificationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.send_notify_code_verification_output.SendNotifyCodeVerificationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.send_notify_code_verification

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.send_notify_code_verification.async_send_notify_code_verification(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.send_notify_code_verification_input.SendNotifyCodeVerificationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.send_notify_code_verification_input

            return capo_endusermessaging.types.send_notify_code_verification_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("SendNotifyCodeVerification", redact_input=_redact_input),
        )
        input_: capo_endusermessaging.types.send_notify_code_verification_input.SendNotifyCodeVerificationInput = {
            "channel": channel,
            "destination_identity": destination_identity,
            "origination_identity": origination_identity,
        }
        if notify_code_configuration is not None:
            input_["notify_code_configuration"] = notify_code_configuration
        if override_channel_parameters is not None:
            input_["override_channel_parameters"] = override_channel_parameters
        if override_code_configuration_parameters is not None:
            input_["override_code_configuration_parameters"] = (
                override_code_configuration_parameters
            )
        if configuration_set_name is not None:
            input_["configuration_set_name"] = configuration_set_name
        if context is not None:
            input_["context"] = context
        if reference_id is not None:
            input_["reference_id"] = reference_id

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
        resource_arn: "capo_endusermessaging.types.amazon_resource_name.AmazonResourceName",
        tags: "capo_endusermessaging.types.tag_list.TagList",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.tag_resource_output.TagResourceOutput":
        """<p>Adds or overwrites the tags on a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>
            tags (list[capo_endusermessaging.types.tag.Tag]): <p>An array of key and value pair tags that are associated with the resource.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Tag a resource

            >>> await client.tag_resource(resource_arn='arn:aws:end-user-messaging:us-east-1:123456789012:brand-profile/bp-abc12345678901234', tags=[{'key': 'Environment', 'value': 'Production'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.tag_resource

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_endusermessaging.types.tag_resource_input.TagResourceInput = {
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
        resource_arn: "capo_endusermessaging.types.amazon_resource_name.AmazonResourceName",
        tag_keys: "capo_endusermessaging.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.untag_resource_output.UntagResourceOutput":
        """<p>Removes the specified tags from a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>
            tag_keys (list[str]): <p>The list of tag keys to remove from the resource.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Remove tags from a resource

            >>> await client.untag_resource(resource_arn='arn:aws:end-user-messaging:us-east-1:123456789012:brand-profile/bp-abc12345678901234', tag_keys=['Environment'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.untag_resource

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_endusermessaging.types.untag_resource_input.UntagResourceInput = {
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

    async def validate_notify_code_verification(
        self,
        *,
        destination_identity: "capo_endusermessaging.types.destination_identity.DestinationIdentity",
        code: "capo_endusermessaging.types.verification_code.VerificationCode",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        reference_id: Optional[
            "capo_endusermessaging.types.reference_id.ReferenceId"
        ] = None,
    ) -> "capo_endusermessaging.types.validate_notify_code_verification_output.ValidateNotifyCodeVerificationOutput":
        """<p>Validates a one-time passcode that a recipient submitted. Validation succeeds when the passcode matches, the validity period has not elapsed, and the maximum number of attempts has not been exceeded.</p>

        Args:
            destination_identity (str): <p>The recipient identifier. For the TEXT and VOICE channels, specify an E.164 phone number. For the WhatsApp channel, specify a WhatsApp address.</p>
            reference_id (str, optional): <p>The caller-supplied reference identifier used to locate the verification. This value must match the value that you supplied to the SendNotifyCodeVerification operation.</p>
            code (str): <p>The one-time passcode that the recipient submitted for validation.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Validate a submitted one-time passcode

            >>> await client.validate_notify_code_verification(destination_identity='+14255550100', reference_id='signup-flow-42', code='123456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.validate_notify_code_verification_input.ValidateNotifyCodeVerificationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.validate_notify_code_verification_output.ValidateNotifyCodeVerificationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.validate_notify_code_verification

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.validate_notify_code_verification.async_validate_notify_code_verification(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.validate_notify_code_verification_input.ValidateNotifyCodeVerificationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.validate_notify_code_verification_input

            return capo_endusermessaging.types.validate_notify_code_verification_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ValidateNotifyCodeVerification", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.validate_notify_code_verification_input.ValidateNotifyCodeVerificationInput = {
            "destination_identity": destination_identity,
            "code": code,
        }
        if reference_id is not None:
            input_["reference_id"] = reference_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_agreement_acceptance(
        self,
        *,
        agreement_name: "capo_endusermessaging.types.agreement_name.AgreementName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
    ) -> "capo_endusermessaging.types.create_agreement_acceptance_output.CreateAgreementAcceptanceOutput":
        """<p>Accepts an agreement for your account. An account has at most one agreement acceptance for each agreement, in any status. If you withdrew an acceptance, use UpdateAgreementAcceptance to accept again. If AWS revoked your acceptance, you can't create a new one.</p>

        Args:
            agreement_name (str): <p>The name of the agreement to accept.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that you associate with the agreement acceptance.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_agreement_acceptance_input.CreateAgreementAcceptanceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_agreement_acceptance_output.CreateAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_agreement_acceptance

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_agreement_acceptance.async_create_agreement_acceptance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.create_agreement_acceptance_output.CreateAgreementAcceptanceOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_agreement_acceptance_output

            return capo_endusermessaging.types.create_agreement_acceptance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateAgreementAcceptance", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.create_agreement_acceptance_input.CreateAgreementAcceptanceInput = {
            "agreement_name": agreement_name
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agreement_acceptance(
        self,
        *,
        acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        include_agreement: Optional[bool] = None,
    ) -> "capo_endusermessaging.types.get_agreement_acceptance_output.GetAgreementAcceptanceOutput":
        """<p>Retrieves an agreement acceptance.</p>

        Args:
            acceptance_id (str): <p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>
            include_agreement (bool, optional): <p>Specifies whether to include the agreement, with a presigned URL for its document, in the response. The default is false.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_agreement_acceptance_input.GetAgreementAcceptanceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.get_agreement_acceptance_output.GetAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_agreement_acceptance

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_agreement_acceptance.async_get_agreement_acceptance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.get_agreement_acceptance_output.GetAgreementAcceptanceOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_agreement_acceptance_output

            return capo_endusermessaging.types.get_agreement_acceptance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgreementAcceptance", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.get_agreement_acceptance_input.GetAgreementAcceptanceInput = {
            "acceptance_id": acceptance_id
        }
        if include_agreement is not None:
            input_["include_agreement"] = include_agreement

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_agreement_acceptance(
        self,
        *,
        acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        acceptance_status: Optional[
            "capo_endusermessaging.types.acceptance_status.AcceptanceStatus"
        ] = None,
        accepted_agreement_version: Optional[
            "capo_endusermessaging.types.agreement_version.AgreementVersion"
        ] = None,
    ) -> "capo_endusermessaging.types.update_agreement_acceptance_output.UpdateAgreementAcceptanceOutput":
        """<p>Withdraws an agreement acceptance, accepts again after a withdrawal, or accepts the latest version of the agreement. You can't update an agreement acceptance while its status is REVOKED.</p>

        Args:
            acceptance_id (str): <p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>
            acceptance_status (capo_endusermessaging.types.acceptance_status.AcceptanceStatus, optional): <p>The new status of the agreement acceptance: WITHDRAWN or ACCEPTED. You can't specify REVOKED, because only AWS revokes agreement acceptances. To change the status from WITHDRAWN to ACCEPTED, you must also specify acceptedAgreementVersion.</p>
            accepted_agreement_version (str, optional): <p>The version of the agreement to accept. It must be the latest version of the agreement. Don't specify it together with an acceptanceStatus of WITHDRAWN.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_agreement_acceptance_input.UpdateAgreementAcceptanceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_agreement_acceptance_output.UpdateAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_agreement_acceptance

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_agreement_acceptance.async_update_agreement_acceptance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.update_agreement_acceptance_output.UpdateAgreementAcceptanceOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_agreement_acceptance_output

            return capo_endusermessaging.types.update_agreement_acceptance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateAgreementAcceptance", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.update_agreement_acceptance_input.UpdateAgreementAcceptanceInput = {
            "acceptance_id": acceptance_id
        }
        if acceptance_status is not None:
            input_["acceptance_status"] = acceptance_status
        if accepted_agreement_version is not None:
            input_["accepted_agreement_version"] = accepted_agreement_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_agreement_acceptance(
        self,
        *,
        acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_agreement_acceptance_output.DeleteAgreementAcceptanceOutput":
        """<p>Deletes an agreement acceptance. A later CreateAgreementAcceptance returns a new ID. You can't delete an agreement acceptance while its status is REVOKED. To withdraw your acceptance but keep the record visible, use UpdateAgreementAcceptance with an acceptanceStatus of WITHDRAWN.</p>

        Args:
            acceptance_id (str): <p>The unique identifier of the agreement acceptance. You can specify one of the following:</p> <ul> <li> <p>The bare ID</p> </li> <li> <p>The full Amazon Resource Name (ARN)</p> </li> </ul>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.delete_agreement_acceptance_input.DeleteAgreementAcceptanceInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.delete_agreement_acceptance_output.DeleteAgreementAcceptanceOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_agreement_acceptance

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.delete_agreement_acceptance.async_delete_agreement_acceptance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgreementAcceptance")
        )
        input_: capo_endusermessaging.types.delete_agreement_acceptance_input.DeleteAgreementAcceptanceInput = {
            "acceptance_id": acceptance_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agreement_acceptances(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        filters: Optional["capo_endusermessaging.types.filter_list.FilterList"] = None,
    ) -> "capo_endusermessaging.types.list_agreement_acceptances_output.ListAgreementAcceptancesOutput":
        """<p>Retrieves a paginated list of the agreement acceptances in your account. The response doesn't include the agreements. Use the nextToken parameter to retrieve additional results. You can filter by the agreementName and acceptanceStatus names.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return for each page. The default and the maximum are 100.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. Specify the nextToken value that a previous response returned.</p>
            filters (list[capo_endusermessaging.types.filter.Filter], optional): <p>The filters to apply to the list. The supported filter names are agreementName and acceptanceStatus.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_agreement_acceptances_input.ListAgreementAcceptancesInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_agreement_acceptances_output.ListAgreementAcceptancesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_agreement_acceptances

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_agreement_acceptances.async_list_agreement_acceptances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_agreement_acceptances_output.ListAgreementAcceptancesOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_agreement_acceptances_output

            return capo_endusermessaging.types.list_agreement_acceptances_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAgreementAcceptances", redact_output=_redact_output),
        )
        input_: capo_endusermessaging.types.list_agreement_acceptances_input.ListAgreementAcceptancesInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filters is not None:
            input_["filters"] = filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_agreement_acceptances(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        filters: Optional["capo_endusermessaging.types.filter_list.FilterList"] = None,
    ) -> "AsyncIterator[capo_endusermessaging.types.agreement_acceptance.AgreementAcceptance]":
        _token = next_token
        while True:
            _response = await self.list_agreement_acceptances(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                filters=filters,
            )
            _page = _resolve_path(_response, ("agreement_acceptances",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_brand_profile(
        self,
        *,
        brand_profile_name: "capo_endusermessaging.types.brand_profile_name.BrandProfileName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
    ) -> "capo_endusermessaging.types.create_brand_profile_output.CreateBrandProfileOutput":
        """<p>Creates a brand profile. A brand profile is a lightweight container that holds your brand identity information as flexible attributes. After you create a brand profile, use the CreateBrandProfileAttributes operation to add company information, addresses, compliance documents, and logos.</p>

        Args:
            brand_profile_name (str): <p>The name of the brand profile. The name can contain alphanumeric characters, underscores, hyphens, and spaces.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that are associated with the resource.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a brand profile

            >>> await client.create_brand_profile(brand_profile_name='AcmeCorp', deletion_protection_enabled=True)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_brand_profile_input.CreateBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_brand_profile_output.CreateBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_brand_profile.async_create_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_brand_profile_input.CreateBrandProfileInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_input

            return capo_endusermessaging.types.create_brand_profile_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateBrandProfile", redact_input=_redact_input),
        )
        input_: capo_endusermessaging.types.create_brand_profile_input.CreateBrandProfileInput = {
            "brand_profile_name": brand_profile_name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_brand_profile(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_brand_profile_output.GetBrandProfileOutput":
        """<p>Retrieves the metadata for a brand profile, including its name, status, deletion protection setting, and timestamps. To retrieve the attributes of the profile, use the ListBrandProfileAttributes operation.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a brand profile

            >>> await client.get_brand_profile(brand_profile_id='bp-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_brand_profile_input.GetBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.get_brand_profile_output.GetBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_brand_profile.async_get_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBrandProfile")
        )
        input_: capo_endusermessaging.types.get_brand_profile_input.GetBrandProfileInput = {
            "brand_profile_id": brand_profile_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_brand_profile_active(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_brand_profile_output.GetBrandProfileOutput":
        """Wait until a brand profile reaches the ACTIVE state.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_endusermessaging.types.get_brand_profile_output.GetBrandProfileOutput | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_brand_profile(  # noqa: F841
                    config_overrides=config_overrides, brand_profile_id=brand_profile_id
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "ACTIVE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "BLOCKED"
            ):
                raise WaiterFailedError(
                    "brand_profile_active",
                    "output status stringEquals BLOCKED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CANCELLED"
            ):
                raise WaiterFailedError(
                    "brand_profile_active",
                    "output status stringEquals CANCELLED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "brand_profile_active",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("brand_profile_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_brand_profile(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        brand_profile_name: Optional[
            "capo_endusermessaging.types.brand_profile_name.BrandProfileName"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
    ) -> "capo_endusermessaging.types.update_brand_profile_output.UpdateBrandProfileOutput":
        """<p>Updates the name or the deletion protection setting of a brand profile. To change the information that is stored in the profile, use the brand profile attribute operations.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            brand_profile_name (str, optional): <p>The name of the brand profile. The name can contain alphanumeric characters, underscores, hyphens, and spaces.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a brand profile name

            >>> await client.update_brand_profile(brand_profile_id='bp-abc12345678901234', brand_profile_name='AcmeCorpUpdated', deletion_protection_enabled=False)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_brand_profile_input.UpdateBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_brand_profile_output.UpdateBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_brand_profile.async_update_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateBrandProfile")
        )
        input_: capo_endusermessaging.types.update_brand_profile_input.UpdateBrandProfileInput = {
            "brand_profile_id": brand_profile_id
        }
        if brand_profile_name is not None:
            input_["brand_profile_name"] = brand_profile_name
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_brand_profile(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_brand_profile_output.DeleteBrandProfileOutput":
        """<p>Deletes a brand profile. This operation also deletes the attributes of the profile and any associated media. The request fails if deletion protection is enabled for the profile.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a brand profile

            >>> await client.delete_brand_profile(brand_profile_id='bp-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.delete_brand_profile_input.DeleteBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.delete_brand_profile_output.DeleteBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.delete_brand_profile.async_delete_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBrandProfile")
        )
        input_: capo_endusermessaging.types.delete_brand_profile_input.DeleteBrandProfileInput = {
            "brand_profile_id": brand_profile_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_brand_profiles(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
    ) -> (
        "capo_endusermessaging.types.list_brand_profiles_output.ListBrandProfilesOutput"
    ):
        """<p>Retrieves a paginated list of the brand profiles in your account. Use the nextToken parameter to retrieve additional results.</p>

        Args:
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List brand profiles

            >>> await client.list_brand_profiles(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_brand_profiles_input.ListBrandProfilesInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_brand_profiles_output.ListBrandProfilesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_brand_profiles

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_brand_profiles.async_list_brand_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBrandProfiles")
        )
        input_: capo_endusermessaging.types.list_brand_profiles_input.ListBrandProfilesInput = {}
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

    async def iter_list_brand_profiles(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
    ) -> (
        "AsyncIterator[capo_endusermessaging.types.brand_profile_info.BrandProfileInfo]"
    ):
        _token = next_token
        while True:
            _response = await self.list_brand_profiles(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("brand_profiles",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_brand_profile_attributes(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attributes: "capo_endusermessaging.types.brand_profile_attribute_input_list.BrandProfileAttributeInputList",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.create_brand_profile_attributes_output.CreateBrandProfileAttributesOutput":
        """<p>Creates up to 10 attributes for a brand profile in a single request. For attributes of type IMAGE or DOCUMENT, the response includes a presigned Amazon S3 URL that you use to upload the media. This operation is atomic: either all of the attributes are created, or none of them are.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attributes (list[capo_endusermessaging.types.brand_profile_attribute_input.BrandProfileAttributeInput]): <p>The brand profile attributes.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a text attribute on a brand profile

            >>> await client.create_brand_profile_attributes(brand_profile_id='bp-abc12345678901234', attributes=[{'attributeName': 'SupportEmail', 'attributeType': 'TEXT', 'attributeValue': 'support@example.com', 'category': 'CONTACT'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_brand_profile_attributes_input.CreateBrandProfileAttributesInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_brand_profile_attributes_output.CreateBrandProfileAttributesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_brand_profile_attributes

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_brand_profile_attributes.async_create_brand_profile_attributes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_brand_profile_attributes_input.CreateBrandProfileAttributesInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_attributes_input

            return capo_endusermessaging.types.create_brand_profile_attributes_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.create_brand_profile_attributes_output.CreateBrandProfileAttributesOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_attributes_output

            return capo_endusermessaging.types.create_brand_profile_attributes_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateBrandProfileAttributes",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.create_brand_profile_attributes_input.CreateBrandProfileAttributesInput = {
            "brand_profile_id": brand_profile_id,
            "attributes": attributes,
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

    async def create_registrations_from_brand_profile(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        registration_types: "capo_endusermessaging.types.registration_type_list.RegistrationTypeList",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.create_registrations_from_brand_profile_output.CreateRegistrationsFromBrandProfileOutput":
        """<p>Creates one or more registrations in the DRAFT state and prefills their fields from the attributes of a brand profile. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            registration_types (list[str]): <p>The registration types to create, for example US_TOLL_FREE_REGISTRATION or SENDER_ID.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create draft registrations from a brand profile

            >>> await client.create_registrations_from_brand_profile(brand_profile_id='bp-abc12345678901234', registration_types=['US_TOLL_FREE_REGISTRATION'], smart_match=True)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_registrations_from_brand_profile_input.CreateRegistrationsFromBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_registrations_from_brand_profile_output.CreateRegistrationsFromBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_registrations_from_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_registrations_from_brand_profile.async_create_registrations_from_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_registrations_from_brand_profile_input.CreateRegistrationsFromBrandProfileInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_registrations_from_brand_profile_input

            return capo_endusermessaging.types.create_registrations_from_brand_profile_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateRegistrationsFromBrandProfile", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.create_registrations_from_brand_profile_input.CreateRegistrationsFromBrandProfileInput = {
            "brand_profile_id": brand_profile_id,
            "registration_types": registration_types,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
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

    async def delete_brand_profile_attribute(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_brand_profile_attribute_output.DeleteBrandProfileAttributeOutput":
        """<p>Deletes a brand profile attribute. If the attribute stores media, this operation also deletes the associated media.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attribute_name (str): <p>The name of the brand profile attribute. The name is unique within a brand profile.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a brand profile attribute

            >>> await client.delete_brand_profile_attribute(brand_profile_id='bp-abc12345678901234', attribute_name='SupportEmail')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.delete_brand_profile_attribute_input.DeleteBrandProfileAttributeInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.delete_brand_profile_attribute_output.DeleteBrandProfileAttributeOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_brand_profile_attribute

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.delete_brand_profile_attribute.async_delete_brand_profile_attribute(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.delete_brand_profile_attribute_input.DeleteBrandProfileAttributeInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.delete_brand_profile_attribute_input

            return capo_endusermessaging.types.delete_brand_profile_attribute_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.delete_brand_profile_attribute_output.DeleteBrandProfileAttributeOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.delete_brand_profile_attribute_output

            return capo_endusermessaging.types.delete_brand_profile_attribute_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DeleteBrandProfileAttribute",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.delete_brand_profile_attribute_input.DeleteBrandProfileAttributeInput = {
            "brand_profile_id": brand_profile_id,
            "attribute_name": attribute_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_brand_profile_attribute(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_brand_profile_attribute_output.GetBrandProfileAttributeOutput":
        """<p>Retrieves a single brand profile attribute.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attribute_name (str): <p>The name of the brand profile attribute. The name is unique within a brand profile.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a brand profile attribute

            >>> await client.get_brand_profile_attribute(brand_profile_id='bp-abc12345678901234', attribute_name='SupportEmail')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_brand_profile_attribute_input.GetBrandProfileAttributeInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.get_brand_profile_attribute_output.GetBrandProfileAttributeOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_brand_profile_attribute

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_brand_profile_attribute.async_get_brand_profile_attribute(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.get_brand_profile_attribute_input.GetBrandProfileAttributeInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_brand_profile_attribute_input

            return capo_endusermessaging.types.get_brand_profile_attribute_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.get_brand_profile_attribute_output.GetBrandProfileAttributeOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_brand_profile_attribute_output

            return capo_endusermessaging.types.get_brand_profile_attribute_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetBrandProfileAttribute",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.get_brand_profile_attribute_input.GetBrandProfileAttributeInput = {
            "brand_profile_id": brand_profile_id,
            "attribute_name": attribute_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_brand_profile_attributes(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_endusermessaging.types.list_brand_profile_attributes_output.ListBrandProfileAttributesOutput":
        """<p>Retrieves a paginated list of the attributes for a brand profile.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List brand profile attributes

            >>> await client.list_brand_profile_attributes(brand_profile_id='bp-abc12345678901234', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_brand_profile_attributes_input.ListBrandProfileAttributesInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_brand_profile_attributes_output.ListBrandProfileAttributesOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_brand_profile_attributes

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_brand_profile_attributes.async_list_brand_profile_attributes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_brand_profile_attributes_output.ListBrandProfileAttributesOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_brand_profile_attributes_output

            return capo_endusermessaging.types.list_brand_profile_attributes_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListBrandProfileAttributes", redact_output=_redact_output
            ),
        )
        input_: capo_endusermessaging.types.list_brand_profile_attributes_input.ListBrandProfileAttributesInput = {
            "brand_profile_id": brand_profile_id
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

    async def iter_list_brand_profile_attributes(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_endusermessaging.types.brand_profile_attribute_summary.BrandProfileAttributeSummary]":
        _token = next_token
        while True:
            _response = await self.list_brand_profile_attributes(
                config_overrides=config_overrides,
                brand_profile_id=brand_profile_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("brand_profile_attributes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_registrations_from_brand_profile(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
    ) -> "capo_endusermessaging.types.list_registrations_from_brand_profile_output.ListRegistrationsFromBrandProfileOutput":
        """<p>Retrieves a paginated list of the registrations that were created from a brand profile through the synchronization operations.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List registrations created from a brand profile

            >>> await client.list_registrations_from_brand_profile(brand_profile_id='bp-abc12345678901234', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_registrations_from_brand_profile_input.ListRegistrationsFromBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_registrations_from_brand_profile_output.ListRegistrationsFromBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_registrations_from_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_registrations_from_brand_profile.async_list_registrations_from_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRegistrationsFromBrandProfile")
        )
        input_: capo_endusermessaging.types.list_registrations_from_brand_profile_input.ListRegistrationsFromBrandProfileInput = {
            "brand_profile_id": brand_profile_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_registrations_from_brand_profile(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_endusermessaging.types.registration_association_summary.RegistrationAssociationSummary]":
        _token = next_token
        while True:
            _response = await self.list_registrations_from_brand_profile(
                config_overrides=config_overrides,
                brand_profile_id=brand_profile_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("registration_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_brand_profile_attribute(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        attribute_value: Optional[
            "capo_endusermessaging.types.brand_profile_attribute_value.BrandProfileAttributeValue"
        ] = None,
        attachment_body: Optional[bytes] = None,
        description: Optional[
            "capo_endusermessaging.types.brand_profile_attribute_description.BrandProfileAttributeDescription"
        ] = None,
        category: Optional[
            "capo_endusermessaging.types.brand_profile_attribute_category.BrandProfileAttributeCategory"
        ] = None,
    ) -> "capo_endusermessaging.types.update_brand_profile_attribute_output.UpdateBrandProfileAttributeOutput":
        """<p>Updates the value, description, or category of an existing brand profile attribute.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            attribute_name (str): <p>The name of the brand profile attribute. The name is unique within a brand profile.</p>
            attribute_value (str, optional): <p>The text value of the attribute. This value applies to attributes of type TEXT.</p>
            attachment_body (bytes, optional): <p>The binary content for an attribute of type IMAGE or DOCUMENT. The content is base64-encoded when it is sent over the wire.</p>
            description (str, optional): <p>A description of the attribute.</p>
            category (str, optional): <p>The category of the attribute.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a brand profile attribute value

            >>> await client.update_brand_profile_attribute(brand_profile_id='bp-abc12345678901234', attribute_name='SupportEmail', attribute_value='help@example.com', category='CONTACT')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_brand_profile_attribute_input.UpdateBrandProfileAttributeInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_brand_profile_attribute_output.UpdateBrandProfileAttributeOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_brand_profile_attribute

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_brand_profile_attribute.async_update_brand_profile_attribute(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_brand_profile_attribute_input.UpdateBrandProfileAttributeInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_brand_profile_attribute_input

            return capo_endusermessaging.types.update_brand_profile_attribute_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.update_brand_profile_attribute_output.UpdateBrandProfileAttributeOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_brand_profile_attribute_output

            return capo_endusermessaging.types.update_brand_profile_attribute_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateBrandProfileAttribute",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.update_brand_profile_attribute_input.UpdateBrandProfileAttributeInput = {
            "brand_profile_id": brand_profile_id,
            "attribute_name": attribute_name,
        }
        if attribute_value is not None:
            input_["attribute_value"] = attribute_value
        if attachment_body is not None:
            input_["attachment_body"] = attachment_body
        if description is not None:
            input_["description"] = description
        if category is not None:
            input_["category"] = category

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_brand_profile_from_registration(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        registration_id: "capo_endusermessaging.types.registration_id_or_arn.RegistrationIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        on_attribute_conflict: Optional[
            "capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict"
        ] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.update_brand_profile_from_registration_output.UpdateBrandProfileFromRegistrationOutput":
        """<p>Imports or refreshes the attributes of an existing brand profile from an existing registration. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            registration_id (str): <p>The identifier or Amazon Resource Name (ARN) of the registration to import attributes from.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            on_attribute_conflict (capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict, optional): <p>Specifies how the service resolves an attribute that already exists. REPLACE overwrites the existing value with the incoming value. PRESERVE keeps the existing value.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a brand profile from a registration

            >>> await client.update_brand_profile_from_registration(brand_profile_id='bp-abc12345678901234', registration_id='reg-abc12345678901234', smart_match=True, on_attribute_conflict='REPLACE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_brand_profile_from_registration_input.UpdateBrandProfileFromRegistrationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_brand_profile_from_registration_output.UpdateBrandProfileFromRegistrationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_brand_profile_from_registration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_brand_profile_from_registration.async_update_brand_profile_from_registration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_brand_profile_from_registration_input.UpdateBrandProfileFromRegistrationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_brand_profile_from_registration_input

            return capo_endusermessaging.types.update_brand_profile_from_registration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateBrandProfileFromRegistration", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.update_brand_profile_from_registration_input.UpdateBrandProfileFromRegistrationInput = {
            "brand_profile_id": brand_profile_id,
            "registration_id": registration_id,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
        if on_attribute_conflict is not None:
            input_["on_attribute_conflict"] = on_attribute_conflict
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

    async def update_registrations_from_brand_profile(
        self,
        *,
        brand_profile_id: "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn",
        registration_ids: "capo_endusermessaging.types.registration_id_list.RegistrationIdList",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        on_attribute_conflict: Optional[
            "capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict"
        ] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.update_registrations_from_brand_profile_output.UpdateRegistrationsFromBrandProfileOutput":
        """<p>Repushes the attributes of a brand profile into existing DRAFT registrations. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            brand_profile_id (str): <p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            registration_ids (list[str]): <p>The identifiers of the registrations.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            on_attribute_conflict (capo_endusermessaging.types.on_attribute_conflict.OnAttributeConflict, optional): <p>Specifies how the service resolves an attribute that already exists. REPLACE overwrites the existing value with the incoming value. PRESERVE keeps the existing value.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update registrations from a brand profile

            >>> await client.update_registrations_from_brand_profile(brand_profile_id='bp-abc12345678901234', registration_ids=['reg-abc12345678901234'], smart_match=True, on_attribute_conflict='PRESERVE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_registrations_from_brand_profile_input.UpdateRegistrationsFromBrandProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_registrations_from_brand_profile_output.UpdateRegistrationsFromBrandProfileOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_registrations_from_brand_profile

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_registrations_from_brand_profile.async_update_registrations_from_brand_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_registrations_from_brand_profile_input.UpdateRegistrationsFromBrandProfileInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_registrations_from_brand_profile_input

            return capo_endusermessaging.types.update_registrations_from_brand_profile_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateRegistrationsFromBrandProfile", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.update_registrations_from_brand_profile_input.UpdateRegistrationsFromBrandProfileInput = {
            "brand_profile_id": brand_profile_id,
            "registration_ids": registration_ids,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
        if on_attribute_conflict is not None:
            input_["on_attribute_conflict"] = on_attribute_conflict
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

    async def create_brand_profile_from_registration(
        self,
        *,
        registration_id: "capo_endusermessaging.types.registration_id_or_arn.RegistrationIdOrArn",
        brand_profile_name: "capo_endusermessaging.types.brand_profile_name.BrandProfileName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        smart_match: Optional[bool] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_endusermessaging.types.create_brand_profile_from_registration_output.CreateBrandProfileFromRegistrationOutput":
        """<p>Creates a brand profile and populates its attributes from an existing registration. This operation runs asynchronously. Use the GetJob operation to track its progress.</p>

        Args:
            registration_id (str): <p>The identifier or Amazon Resource Name (ARN) of the registration to populate the brand profile from.</p>
            brand_profile_name (str): <p>The name of the brand profile. The name can contain alphanumeric characters, underscores, hyphens, and spaces.</p>
            smart_match (bool, optional): <p>Specifies whether to use semantic field mapping between brand profile attributes and registration fields. The default is true. When false, the service maps fields using a fixed set of standard field types.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that are associated with the resource.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a brand profile from a registration

            >>> await client.create_brand_profile_from_registration(registration_id='reg-abc12345678901234', brand_profile_name='AcmeCorp', smart_match=True)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_brand_profile_from_registration_input.CreateBrandProfileFromRegistrationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_brand_profile_from_registration_output.CreateBrandProfileFromRegistrationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_brand_profile_from_registration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_brand_profile_from_registration.async_create_brand_profile_from_registration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_brand_profile_from_registration_input.CreateBrandProfileFromRegistrationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_brand_profile_from_registration_input

            return capo_endusermessaging.types.create_brand_profile_from_registration_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateBrandProfileFromRegistration", redact_input=_redact_input
            ),
        )
        input_: capo_endusermessaging.types.create_brand_profile_from_registration_input.CreateBrandProfileFromRegistrationInput = {
            "registration_id": registration_id,
            "brand_profile_name": brand_profile_name,
        }
        if smart_match is not None:
            input_["smart_match"] = smart_match
        if tags is not None:
            input_["tags"] = tags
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

    async def create_notify_code_configuration(
        self,
        *,
        notify_code_configuration_name: "capo_endusermessaging.types.notify_code_configuration_name.NotifyCodeConfigurationName",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        code_configuration_parameters: Optional[
            "capo_endusermessaging.types.code_configuration_parameters.CodeConfigurationParameters"
        ] = None,
        channel_parameters: Optional[
            "capo_endusermessaging.types.channel_parameters.ChannelParameters"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
        client_token: Optional[
            "capo_endusermessaging.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_endusermessaging.types.tag_list.TagList"] = None,
    ) -> "capo_endusermessaging.types.create_notify_code_configuration_output.CreateNotifyCodeConfigurationOutput":
        """<p>Creates a notify code configuration. A notify code configuration is a reusable policy that defines how one-time passcodes are generated and rendered, including the code type, length, validity period, maximum number of attempts, and channel templates.</p>

        Args:
            notify_code_configuration_name (str): <p>The name of the notify code configuration.</p>
            code_configuration_parameters (capo_endusermessaging.types.code_configuration_parameters.CodeConfigurationParameters, optional): <p>The passcode policy parameters, including the code type, length, validity period, and maximum number of attempts. Each member is optional. When you omit a member, no value is applied at create time and the default is applied when a passcode is sent.</p>
            channel_parameters (capo_endusermessaging.types.channel_parameters.ChannelParameters, optional): <p>The channel-specific parameters used to render and deliver the one-time passcode. Provide parameters for any subset of channels. Each member configures one delivery route, and the route that is selected at send time uses the matching channel.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not specify a client token, the AWS SDK automatically generates one.</p>
            tags (list[capo_endusermessaging.types.tag.Tag], optional): <p>An array of key and value pair tags that are associated with the resource.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a notify code configuration

            >>> await client.create_notify_code_configuration(notify_code_configuration_name='SignupOtp', code_configuration_parameters={'codeType': 'NUMERIC', 'codeLength': 6, 'validityPeriodMinutes': 10, 'maxAttempts': 3}, channel_parameters={'text': {'inlineTemplateBody': 'Your verification code is {{code}}.'}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.create_notify_code_configuration_input.CreateNotifyCodeConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.create_notify_code_configuration_output.CreateNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.create_notify_code_configuration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.create_notify_code_configuration.async_create_notify_code_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.create_notify_code_configuration_input.CreateNotifyCodeConfigurationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_notify_code_configuration_input

            return capo_endusermessaging.types.create_notify_code_configuration_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.create_notify_code_configuration_output.CreateNotifyCodeConfigurationOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.create_notify_code_configuration_output

            return capo_endusermessaging.types.create_notify_code_configuration_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateNotifyCodeConfiguration",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.create_notify_code_configuration_input.CreateNotifyCodeConfigurationInput = {
            "notify_code_configuration_name": notify_code_configuration_name
        }
        if code_configuration_parameters is not None:
            input_["code_configuration_parameters"] = code_configuration_parameters
        if channel_parameters is not None:
            input_["channel_parameters"] = channel_parameters
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_notify_code_configuration(
        self,
        *,
        notify_code_configuration_id: "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.get_notify_code_configuration_output.GetNotifyCodeConfigurationOutput":
        """<p>Retrieves a notify code configuration.</p>

        Args:
            notify_code_configuration_id (str): <p>The unique identifier of the notify code configuration. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a notify code configuration

            >>> await client.get_notify_code_configuration(notify_code_configuration_id='ncc-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.get_notify_code_configuration_input.GetNotifyCodeConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.get_notify_code_configuration_output.GetNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.get_notify_code_configuration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.get_notify_code_configuration.async_get_notify_code_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.get_notify_code_configuration_output.GetNotifyCodeConfigurationOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.get_notify_code_configuration_output

            return capo_endusermessaging.types.get_notify_code_configuration_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetNotifyCodeConfiguration", redact_output=_redact_output
            ),
        )
        input_: capo_endusermessaging.types.get_notify_code_configuration_input.GetNotifyCodeConfigurationInput = {
            "notify_code_configuration_id": notify_code_configuration_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_notify_code_configuration(
        self,
        *,
        notify_code_configuration_id: "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        notify_code_configuration_name: Optional[
            "capo_endusermessaging.types.notify_code_configuration_name.NotifyCodeConfigurationName"
        ] = None,
        code_configuration_parameters: Optional[
            "capo_endusermessaging.types.update_code_configuration_parameters.UpdateCodeConfigurationParameters"
        ] = None,
        channel_parameters: Optional[
            "capo_endusermessaging.types.update_channel_parameters.UpdateChannelParameters"
        ] = None,
        deletion_protection_enabled: Optional[bool] = None,
    ) -> "capo_endusermessaging.types.update_notify_code_configuration_output.UpdateNotifyCodeConfigurationOutput":
        """<p>Updates the mutable fields of a notify code configuration. Only the fields that you supply are changed. For the template and language fields, supplying an empty value clears the currently stored value.</p>

        Args:
            notify_code_configuration_id (str): <p>The unique identifier of the notify code configuration. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>
            notify_code_configuration_name (str, optional): <p>The name of the notify code configuration.</p>
            code_configuration_parameters (capo_endusermessaging.types.update_code_configuration_parameters.UpdateCodeConfigurationParameters, optional): <p>The updated passcode policy parameters, including the code type, length, validity period, and maximum number of attempts. When you omit a member, its current value is preserved.</p>
            channel_parameters (capo_endusermessaging.types.update_channel_parameters.UpdateChannelParameters, optional): <p>The updated channel-specific parameters used to render and deliver the one-time passcode. This is a loose, nested update: when you omit a channel, that channel's parameters remain unchanged. Within a supplied channel, an empty string on a string member, or an empty map on the destination-country parameters, clears the currently stored value, and absent members preserve the current value.</p>
            deletion_protection_enabled (bool, optional): <p>Specifies whether deletion protection is enabled. When enabled, the resource cannot be deleted until deletion protection is turned off.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a notify code configuration

            >>> await client.update_notify_code_configuration(notify_code_configuration_id='ncc-abc12345678901234', code_configuration_parameters={'codeLength': 8, 'validityPeriodMinutes': 15})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.update_notify_code_configuration_input.UpdateNotifyCodeConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.update_notify_code_configuration_output.UpdateNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.update_notify_code_configuration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.update_notify_code_configuration.async_update_notify_code_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_endusermessaging.types.update_notify_code_configuration_input.UpdateNotifyCodeConfigurationInput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_notify_code_configuration_input

            return capo_endusermessaging.types.update_notify_code_configuration_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_endusermessaging.types.update_notify_code_configuration_output.UpdateNotifyCodeConfigurationOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.update_notify_code_configuration_output

            return capo_endusermessaging.types.update_notify_code_configuration_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateNotifyCodeConfiguration",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_endusermessaging.types.update_notify_code_configuration_input.UpdateNotifyCodeConfigurationInput = {
            "notify_code_configuration_id": notify_code_configuration_id
        }
        if notify_code_configuration_name is not None:
            input_["notify_code_configuration_name"] = notify_code_configuration_name
        if code_configuration_parameters is not None:
            input_["code_configuration_parameters"] = code_configuration_parameters
        if channel_parameters is not None:
            input_["channel_parameters"] = channel_parameters
        if deletion_protection_enabled is not None:
            input_["deletion_protection_enabled"] = deletion_protection_enabled

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_notify_code_configuration(
        self,
        *,
        notify_code_configuration_id: "capo_endusermessaging.types.notify_code_configuration_id_or_arn.NotifyCodeConfigurationIdOrArn",
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
    ) -> "capo_endusermessaging.types.delete_notify_code_configuration_output.DeleteNotifyCodeConfigurationOutput":
        """<p>Deletes a notify code configuration. Verifications that are already in progress are not affected, because they capture the policy at the time that the passcode was sent.</p>

        Args:
            notify_code_configuration_id (str): <p>The unique identifier of the notify code configuration. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.resource_not_found_exception.ResourceNotFoundException: <p>The request references a resource that does not exist. Verify that the resource identifier is correct and try your request again.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a notify code configuration

            >>> await client.delete_notify_code_configuration(notify_code_configuration_id='ncc-abc12345678901234')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.delete_notify_code_configuration_input.DeleteNotifyCodeConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.delete_notify_code_configuration_output.DeleteNotifyCodeConfigurationOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.delete_notify_code_configuration

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.delete_notify_code_configuration.async_delete_notify_code_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteNotifyCodeConfiguration")
        )
        input_: capo_endusermessaging.types.delete_notify_code_configuration_input.DeleteNotifyCodeConfigurationInput = {
            "notify_code_configuration_id": notify_code_configuration_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_notify_code_configurations(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
    ) -> "capo_endusermessaging.types.list_notify_code_configurations_output.ListNotifyCodeConfigurationsOutput":
        """<p>Retrieves a paginated list of the notify code configurations in your account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return per page.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned when more results are available, and is null when there are no more results to return.</p>

        Raises:
            capo_endusermessaging.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_endusermessaging.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of the request.</p>
            capo_endusermessaging.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded the allowed request rate.</p>
            capo_endusermessaging.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service. Check your request parameters and retry the request.</p>
            capo_endusermessaging.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List notify code configurations

            >>> await client.list_notify_code_configurations(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_endusermessaging.types.list_notify_code_configurations_input.ListNotifyCodeConfigurationsInput]",
        ) -> AsyncOperationResponse[
            "capo_endusermessaging.types.list_notify_code_configurations_output.ListNotifyCodeConfigurationsOutput"
        ]:
            import capo_endusermessaging._operations.end_user_messaging.list_notify_code_configurations

            (
                output,
                http_response,
            ) = await capo_endusermessaging._operations.end_user_messaging.list_notify_code_configurations.async_list_notify_code_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_endusermessaging.types.list_notify_code_configurations_output.ListNotifyCodeConfigurationsOutput",
        ) -> dict[str, Any]:
            import capo_endusermessaging.types.list_notify_code_configurations_output

            return capo_endusermessaging.types.list_notify_code_configurations_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListNotifyCodeConfigurations", redact_output=_redact_output
            ),
        )
        input_: capo_endusermessaging.types.list_notify_code_configurations_input.ListNotifyCodeConfigurationsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_notify_code_configurations(
        self,
        *,
        config_overrides: Optional[AsyncEndUserMessagingClientConfig] = None,
        max_results: Optional[
            "capo_endusermessaging.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_endusermessaging.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_endusermessaging.types.notify_code_configuration.NotifyCodeConfiguration]":
        _token = next_token
        while True:
            _response = await self.list_notify_code_configurations(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("notify_code_configurations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
