"""Generated from Smithy shape ``com.amazonaws.signer#WallabyService``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_signer._auth._signers
import capo_signer._auth._sigv4
from capo_signer._async import anysleep
from capo_signer._auth._identity import Credentials
from capo_signer._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_signer._auth._zapros_handler import AuthMiddleware
from capo_signer._pagination import resolve_path as _resolve_path
from capo_signer._services._aws_config import aaws_config
from capo_signer._services._pipeline import (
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
from capo_signer._waiters import path_matches
from capo_signer.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_signer.types.account_id
    import capo_signer.types.add_profile_permission_request
    import capo_signer.types.add_profile_permission_response
    import capo_signer.types.arn
    import capo_signer.types.bool
    import capo_signer.types.cancel_signing_profile_request
    import capo_signer.types.certificate_hashes
    import capo_signer.types.client_request_token
    import capo_signer.types.describe_signing_job_request
    import capo_signer.types.describe_signing_job_response
    import capo_signer.types.destination
    import capo_signer.types.get_revocation_status_request
    import capo_signer.types.get_revocation_status_response
    import capo_signer.types.get_signing_platform_request
    import capo_signer.types.get_signing_platform_response
    import capo_signer.types.get_signing_profile_request
    import capo_signer.types.get_signing_profile_response
    import capo_signer.types.job_id
    import capo_signer.types.list_profile_permissions_request
    import capo_signer.types.list_profile_permissions_response
    import capo_signer.types.list_signing_jobs_request
    import capo_signer.types.list_signing_jobs_response
    import capo_signer.types.list_signing_platforms_request
    import capo_signer.types.list_signing_platforms_response
    import capo_signer.types.list_signing_profiles_request
    import capo_signer.types.list_signing_profiles_response
    import capo_signer.types.list_tags_for_resource_request
    import capo_signer.types.list_tags_for_resource_response
    import capo_signer.types.max_results
    import capo_signer.types.next_token
    import capo_signer.types.payload
    import capo_signer.types.platform_id
    import capo_signer.types.profile_name
    import capo_signer.types.profile_version
    import capo_signer.types.put_signing_profile_request
    import capo_signer.types.put_signing_profile_response
    import capo_signer.types.remove_profile_permission_request
    import capo_signer.types.remove_profile_permission_response
    import capo_signer.types.requested_by
    import capo_signer.types.revocation_reason_string
    import capo_signer.types.revoke_signature_request
    import capo_signer.types.revoke_signing_profile_request
    import capo_signer.types.sign_payload_request
    import capo_signer.types.sign_payload_response
    import capo_signer.types.signature_validity_period
    import capo_signer.types.signing_material
    import capo_signer.types.signing_parameters
    import capo_signer.types.signing_platform_overrides
    import capo_signer.types.signing_status
    import capo_signer.types.source
    import capo_signer.types.start_signing_job_request
    import capo_signer.types.start_signing_job_response
    import capo_signer.types.statuses
    import capo_signer.types.string
    import capo_signer.types.tag_key_list
    import capo_signer.types.tag_map
    import capo_signer.types.tag_resource_request
    import capo_signer.types.tag_resource_response
    import capo_signer.types.timestamp
    import capo_signer.types.untag_resource_request
    import capo_signer.types.untag_resource_response


class AsyncsignerClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncsignerClient:
    """A client for the ``signer`` service.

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
        self._config = AsyncsignerClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncsignerClientConfig = config_overrides or {}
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

    async def add_profile_permission(
        self,
        *,
        profile_name: "capo_signer.types.profile_name.ProfileName",
        action: "capo_signer.types.string.String",
        principal: "capo_signer.types.string.String",
        statement_id: "capo_signer.types.string.String",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        profile_version: Optional[
            "capo_signer.types.profile_version.ProfileVersion"
        ] = None,
        revision_id: Optional["capo_signer.types.string.String"] = None,
    ) -> (
        "capo_signer.types.add_profile_permission_response.AddProfilePermissionResponse"
    ):
        """<p>Adds cross-account permissions to a signing profile.</p>

        Args:
            profile_name (str): <p>The human-readable name of the signing profile.</p>
            profile_version (str, optional): <p>The version of the signing profile.</p>
            action (str): <p>For cross-account signing. Grant a designated account permission to perform one or more of the following actions. Each action is associated with a specific API's operations. For more information about cross-account signing, see <a href="http://docs.aws.amazon.com/signer/latest/developerguide/signing-profile-cross-account.html">Using cross-account signing with signing profiles</a> in the <i>AWS Signer Developer Guide</i>.</p> <p>You can designate the following actions to an account.</p> <ul> <li> <p> <code>signer:StartSigningJob</code>. This action isn't supported for container image workflows. For details, see <a>StartSigningJob</a>.</p> </li> <li> <p> <code>signer:SignPayload</code>. This action isn't supported for AWS Lambda workflows. For details, see <a>SignPayload</a> </p> </li> <li> <p> <code>signer:GetSigningProfile</code>. For details, see <a>GetSigningProfile</a>.</p> </li> <li> <p> <code>signer:RevokeSignature</code>. For details, see <a>RevokeSignature</a>.</p> </li> </ul>
            principal (str): <p>The AWS principal receiving cross-account permissions. This may be an IAM role or another AWS account ID.</p>
            revision_id (str, optional): <p>A unique identifier for the current profile revision.</p>
            statement_id (str): <p>A unique identifier for the cross-account permission statement.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.conflict_exception.ConflictException: <p>The resource encountered a conflicting state.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.service_limit_exceeded_exception.ServiceLimitExceededException: <p>The client is making a request that exceeds service limits.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.add_profile_permission_request.AddProfilePermissionRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.add_profile_permission_response.AddProfilePermissionResponse"
        ]:
            import capo_signer._operations.wallaby_service.add_profile_permission

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.add_profile_permission.async_add_profile_permission(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddProfilePermission")
        )
        input_: capo_signer.types.add_profile_permission_request.AddProfilePermissionRequest = {
            "profile_name": profile_name,
            "action": action,
            "principal": principal,
            "statement_id": statement_id,
        }
        if profile_version is not None:
            input_["profile_version"] = profile_version
        if revision_id is not None:
            input_["revision_id"] = revision_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_signing_profile(
        self,
        *,
        profile_name: "capo_signer.types.profile_name.ProfileName",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> None:
        """<p>Changes the state of an <code>ACTIVE</code> signing profile to <code>CANCELED</code>. A canceled profile is still viewable with the <code>ListSigningProfiles</code> operation, but it cannot perform new signing jobs. See <a href="https://docs.aws.amazon.com/signer/latest/developerguide/retention.html">Data Retention</a> for more information on scheduled deletion of a canceled signing profile.</p>

        Args:
            profile_name (str): <p>The name of the signing profile to be canceled.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.cancel_signing_profile_request.CancelSigningProfileRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_signer._operations.wallaby_service.cancel_signing_profile

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.cancel_signing_profile.async_cancel_signing_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelSigningProfile")
        )
        input_: capo_signer.types.cancel_signing_profile_request.CancelSigningProfileRequest = {
            "profile_name": profile_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_signing_job(
        self,
        *,
        job_id: "capo_signer.types.job_id.JobId",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> "capo_signer.types.describe_signing_job_response.DescribeSigningJobResponse":
        """<p>Returns information about a specific code signing job. You specify the job by using the <code>jobId</code> value that is returned by the <a>StartSigningJob</a> operation. </p>

        Args:
            job_id (str): <p>The ID of the signing job on input.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.describe_signing_job_request.DescribeSigningJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.describe_signing_job_response.DescribeSigningJobResponse"
        ]:
            import capo_signer._operations.wallaby_service.describe_signing_job

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.describe_signing_job.async_describe_signing_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSigningJob")
        )
        input_: capo_signer.types.describe_signing_job_request.DescribeSigningJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_successful_signing_job(
        self,
        *,
        job_id: "capo_signer.types.job_id.JobId",
        max_wait_time: float,
        min_delay: float = 20,
        max_delay: float = 120,
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> "capo_signer.types.describe_signing_job_response.DescribeSigningJobResponse":
        """Wait for successful_signing_job.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            job_id (str): <p>The ID of the signing job on input.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_signer.types.describe_signing_job_response.DescribeSigningJobResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_signing_job(  # noqa: F841
                    config_overrides=config_overrides, job_id=job_id
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "Succeeded"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "Failed"
            ):
                raise WaiterFailedError(
                    "successful_signing_job",
                    "output status stringEquals Failed (state=failure)",
                )
            elif op_error is not None and op_error.code == "ResourceNotFoundException":
                raise WaiterFailedError(
                    "successful_signing_job",
                    "errorType=ResourceNotFoundException (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("successful_signing_job", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def get_revocation_status(
        self,
        *,
        signature_timestamp: "capo_signer.types.timestamp.Timestamp",
        platform_id: "capo_signer.types.platform_id.PlatformId",
        profile_version_arn: "capo_signer.types.arn.Arn",
        job_arn: "capo_signer.types.arn.Arn",
        certificate_hashes: "capo_signer.types.certificate_hashes.CertificateHashes",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> "capo_signer.types.get_revocation_status_response.GetRevocationStatusResponse":
        r"""<p>Retrieves the revocation status of one or more of the signing profile, signing job, and signing certificate.</p>

        Args:
            signature_timestamp (datetime.datetime): <p>The timestamp of the signature that validates the profile or job.</p>
            platform_id (str): <p>The ID of a signing platform. </p>
            profile_version_arn (str): <p>The version of a signing profile.</p>
            job_arn (str): <p>The ARN of a signing job.</p>
            certificate_hashes (list[str]): <p>A list of composite signed hashes that identify certificates.</p> <p>A certificate identifier consists of a subject certificate TBS hash (signed by the parent CA) combined with a parent CA TBS hash (signed by the parent CA’s CA). Root certificates are defined as their own CA.</p> <p>The following example shows how to calculate a hash for this parameter using OpenSSL commands: </p> <p> <code>openssl asn1parse -in childCert.pem -strparse 4 -out childCert.tbs</code> </p> <p> <code>openssl sha384 < childCert.tbs -binary > childCertTbsHash</code> </p> <p> <code>openssl asn1parse -in parentCert.pem -strparse 4 -out parentCert.tbs</code> </p> <p> <code>openssl sha384 < parentCert.tbs -binary > parentCertTbsHash xxd -p childCertTbsHash > certificateHash.hex xxd -p parentCertTbsHash >> certificateHash.hex</code> </p> <p> <code>cat certificateHash.hex | tr -d '\n'</code> </p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.get_revocation_status_request.GetRevocationStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.get_revocation_status_response.GetRevocationStatusResponse"
        ]:
            import capo_signer._operations.wallaby_service.get_revocation_status

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.get_revocation_status.async_get_revocation_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRevocationStatus")
        )
        input_: capo_signer.types.get_revocation_status_request.GetRevocationStatusRequest = {
            "signature_timestamp": signature_timestamp,
            "platform_id": platform_id,
            "profile_version_arn": profile_version_arn,
            "job_arn": job_arn,
            "certificate_hashes": certificate_hashes,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_signing_platform(
        self,
        *,
        platform_id: "capo_signer.types.platform_id.PlatformId",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> "capo_signer.types.get_signing_platform_response.GetSigningPlatformResponse":
        """<p>Returns information on a specific signing platform.</p>

        Args:
            platform_id (str): <p>The ID of the target signing platform.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.get_signing_platform_request.GetSigningPlatformRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.get_signing_platform_response.GetSigningPlatformResponse"
        ]:
            import capo_signer._operations.wallaby_service.get_signing_platform

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.get_signing_platform.async_get_signing_platform(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSigningPlatform")
        )
        input_: capo_signer.types.get_signing_platform_request.GetSigningPlatformRequest = {
            "platform_id": platform_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_signing_profile(
        self,
        *,
        profile_name: "capo_signer.types.profile_name.ProfileName",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        profile_owner: Optional["capo_signer.types.account_id.AccountId"] = None,
    ) -> "capo_signer.types.get_signing_profile_response.GetSigningProfileResponse":
        """<p>Returns information on a specific signing profile.</p>

        Args:
            profile_name (str): <p>The name of the target signing profile.</p>
            profile_owner (str, optional): <p>The AWS account ID of the profile owner.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.get_signing_profile_request.GetSigningProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.get_signing_profile_response.GetSigningProfileResponse"
        ]:
            import capo_signer._operations.wallaby_service.get_signing_profile

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.get_signing_profile.async_get_signing_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSigningProfile")
        )
        input_: capo_signer.types.get_signing_profile_request.GetSigningProfileRequest = {
            "profile_name": profile_name
        }
        if profile_owner is not None:
            input_["profile_owner"] = profile_owner

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_profile_permissions(
        self,
        *,
        profile_name: "capo_signer.types.profile_name.ProfileName",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        next_token: Optional["capo_signer.types.string.String"] = None,
    ) -> "capo_signer.types.list_profile_permissions_response.ListProfilePermissionsResponse":
        """<p>Lists the cross-account permissions associated with a signing profile.</p>

        Args:
            profile_name (str): <p>Name of the signing profile containing the cross-account permissions.</p>
            next_token (str, optional): <p>String for specifying the next set of paginated results.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.list_profile_permissions_request.ListProfilePermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.list_profile_permissions_response.ListProfilePermissionsResponse"
        ]:
            import capo_signer._operations.wallaby_service.list_profile_permissions

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.list_profile_permissions.async_list_profile_permissions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProfilePermissions")
        )
        input_: capo_signer.types.list_profile_permissions_request.ListProfilePermissionsRequest = {
            "profile_name": profile_name
        }
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_signing_jobs(
        self,
        *,
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        status: Optional["capo_signer.types.signing_status.SigningStatus"] = None,
        platform_id: Optional["capo_signer.types.platform_id.PlatformId"] = None,
        requested_by: Optional["capo_signer.types.requested_by.RequestedBy"] = None,
        max_results: Optional["capo_signer.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_signer.types.next_token.NextToken"] = None,
        is_revoked: Optional["capo_signer.types.bool.bool"] = None,
        signature_expires_before: Optional[
            "capo_signer.types.timestamp.Timestamp"
        ] = None,
        signature_expires_after: Optional[
            "capo_signer.types.timestamp.Timestamp"
        ] = None,
        job_invoker: Optional["capo_signer.types.account_id.AccountId"] = None,
    ) -> "capo_signer.types.list_signing_jobs_response.ListSigningJobsResponse":
        """<p>Lists all your signing jobs. You can use the <code>maxResults</code> parameter to limit the number of signing jobs that are returned in the response. If additional jobs remain to be listed, AWS Signer returns a <code>nextToken</code> value. Use this value in subsequent calls to <code>ListSigningJobs</code> to fetch the remaining values. You can continue calling <code>ListSigningJobs</code> with your <code>maxResults</code> parameter and with new values that Signer returns in the <code>nextToken</code> parameter until all of your signing jobs have been returned. </p>

        Args:
            status (capo_signer.types.signing_status.SigningStatus, optional): <p>A status value with which to filter your results.</p>
            platform_id (str, optional): <p>The ID of microcontroller platform that you specified for the distribution of your code image.</p>
            requested_by (str, optional): <p>The IAM principal that requested the signing job.</p>
            max_results (int, optional): <p>Specifies the maximum number of items to return in the response. Use this parameter when paginating results. If additional items exist beyond the number you specify, the <code>nextToken</code> element is set in the response. Use the <code>nextToken</code> value in a subsequent request to retrieve additional items. </p>
            next_token (str, optional): <p>String for specifying the next set of paginated results to return. After you receive a response with truncated results, use this parameter in a subsequent request. Set it to the value of <code>nextToken</code> from the response that you just received.</p>
            is_revoked (bool, optional): <p>Filters results to return only signing jobs with revoked signatures.</p>
            signature_expires_before (datetime.datetime, optional): <p>Filters results to return only signing jobs with signatures expiring before a specified timestamp.</p>
            signature_expires_after (datetime.datetime, optional): <p>Filters results to return only signing jobs with signatures expiring after a specified timestamp.</p>
            job_invoker (str, optional): <p>Filters results to return only signing jobs initiated by a specified IAM entity.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.list_signing_jobs_request.ListSigningJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.list_signing_jobs_response.ListSigningJobsResponse"
        ]:
            import capo_signer._operations.wallaby_service.list_signing_jobs

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.list_signing_jobs.async_list_signing_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSigningJobs")
        )
        input_: capo_signer.types.list_signing_jobs_request.ListSigningJobsRequest = {}
        if status is not None:
            input_["status"] = status
        if platform_id is not None:
            input_["platform_id"] = platform_id
        if requested_by is not None:
            input_["requested_by"] = requested_by
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if is_revoked is not None:
            input_["is_revoked"] = is_revoked
        if signature_expires_before is not None:
            input_["signature_expires_before"] = signature_expires_before
        if signature_expires_after is not None:
            input_["signature_expires_after"] = signature_expires_after
        if job_invoker is not None:
            input_["job_invoker"] = job_invoker

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_signing_jobs(
        self,
        *,
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        status: Optional["capo_signer.types.signing_status.SigningStatus"] = None,
        platform_id: Optional["capo_signer.types.platform_id.PlatformId"] = None,
        requested_by: Optional["capo_signer.types.requested_by.RequestedBy"] = None,
        max_results: Optional["capo_signer.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_signer.types.next_token.NextToken"] = None,
        is_revoked: Optional["capo_signer.types.bool.bool"] = None,
        signature_expires_before: Optional[
            "capo_signer.types.timestamp.Timestamp"
        ] = None,
        signature_expires_after: Optional[
            "capo_signer.types.timestamp.Timestamp"
        ] = None,
        job_invoker: Optional["capo_signer.types.account_id.AccountId"] = None,
    ) -> "AsyncIterator[capo_signer.types.list_signing_jobs_response.ListSigningJobsResponse]":
        _token = next_token
        while True:
            _response = await self.list_signing_jobs(
                config_overrides=config_overrides,
                status=status,
                platform_id=platform_id,
                requested_by=requested_by,
                max_results=max_results,
                next_token=_token,
                is_revoked=is_revoked,
                signature_expires_before=signature_expires_before,
                signature_expires_after=signature_expires_after,
                job_invoker=job_invoker,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_signing_platforms(
        self,
        *,
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        category: Optional["capo_signer.types.string.String"] = None,
        partner: Optional["capo_signer.types.string.String"] = None,
        target: Optional["capo_signer.types.string.String"] = None,
        max_results: Optional["capo_signer.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_signer.types.string.String"] = None,
    ) -> (
        "capo_signer.types.list_signing_platforms_response.ListSigningPlatformsResponse"
    ):
        """<p>Lists all signing platforms available in AWS Signer that match the request parameters. If additional jobs remain to be listed, Signer returns a <code>nextToken</code> value. Use this value in subsequent calls to <code>ListSigningJobs</code> to fetch the remaining values. You can continue calling <code>ListSigningJobs</code> with your <code>maxResults</code> parameter and with new values that Signer returns in the <code>nextToken</code> parameter until all of your signing jobs have been returned.</p>

        Args:
            category (str, optional): <p>The category type of a signing platform.</p>
            partner (str, optional): <p>Any partner entities connected to a signing platform.</p>
            target (str, optional): <p>The validation template that is used by the target signing platform.</p>
            max_results (int, optional): <p>The maximum number of results to be returned by this operation.</p>
            next_token (str, optional): <p>Value for specifying the next set of paginated results to return. After you receive a response with truncated results, use this parameter in a subsequent request. Set it to the value of <code>nextToken</code> from the response that you just received.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.list_signing_platforms_request.ListSigningPlatformsRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.list_signing_platforms_response.ListSigningPlatformsResponse"
        ]:
            import capo_signer._operations.wallaby_service.list_signing_platforms

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.list_signing_platforms.async_list_signing_platforms(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSigningPlatforms")
        )
        input_: capo_signer.types.list_signing_platforms_request.ListSigningPlatformsRequest = {}
        if category is not None:
            input_["category"] = category
        if partner is not None:
            input_["partner"] = partner
        if target is not None:
            input_["target"] = target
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

    async def iter_list_signing_platforms(
        self,
        *,
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        category: Optional["capo_signer.types.string.String"] = None,
        partner: Optional["capo_signer.types.string.String"] = None,
        target: Optional["capo_signer.types.string.String"] = None,
        max_results: Optional["capo_signer.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_signer.types.string.String"] = None,
    ) -> "AsyncIterator[capo_signer.types.list_signing_platforms_response.ListSigningPlatformsResponse]":
        _token = next_token
        while True:
            _response = await self.list_signing_platforms(
                config_overrides=config_overrides,
                category=category,
                partner=partner,
                target=target,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_signing_profiles(
        self,
        *,
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        include_canceled: Optional["capo_signer.types.bool.bool"] = None,
        max_results: Optional["capo_signer.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_signer.types.next_token.NextToken"] = None,
        platform_id: Optional["capo_signer.types.platform_id.PlatformId"] = None,
        statuses: Optional["capo_signer.types.statuses.Statuses"] = None,
    ) -> "capo_signer.types.list_signing_profiles_response.ListSigningProfilesResponse":
        """<p>Lists all available signing profiles in your AWS account. Returns only profiles with an <code>ACTIVE</code> status unless the <code>includeCanceled</code> request field is set to <code>true</code>. If additional jobs remain to be listed, AWS Signer returns a <code>nextToken</code> value. Use this value in subsequent calls to <code>ListSigningJobs</code> to fetch the remaining values. You can continue calling <code>ListSigningJobs</code> with your <code>maxResults</code> parameter and with new values that Signer returns in the <code>nextToken</code> parameter until all of your signing jobs have been returned.</p>

        Args:
            include_canceled (bool, optional): <p>Designates whether to include profiles with the status of <code>CANCELED</code>.</p>
            max_results (int, optional): <p>The maximum number of profiles to be returned.</p>
            next_token (str, optional): <p>Value for specifying the next set of paginated results to return. After you receive a response with truncated results, use this parameter in a subsequent request. Set it to the value of <code>nextToken</code> from the response that you just received.</p>
            platform_id (str, optional): <p>Filters results to return only signing jobs initiated for a specified signing platform.</p>
            statuses (list[capo_signer.types.signing_profile_status.SigningProfileStatus], optional): <p>Filters results to return only signing jobs with statuses in the specified list.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.list_signing_profiles_request.ListSigningProfilesRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.list_signing_profiles_response.ListSigningProfilesResponse"
        ]:
            import capo_signer._operations.wallaby_service.list_signing_profiles

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.list_signing_profiles.async_list_signing_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSigningProfiles")
        )
        input_: capo_signer.types.list_signing_profiles_request.ListSigningProfilesRequest = {}
        if include_canceled is not None:
            input_["include_canceled"] = include_canceled
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if platform_id is not None:
            input_["platform_id"] = platform_id
        if statuses is not None:
            input_["statuses"] = statuses

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_signing_profiles(
        self,
        *,
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        include_canceled: Optional["capo_signer.types.bool.bool"] = None,
        max_results: Optional["capo_signer.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_signer.types.next_token.NextToken"] = None,
        platform_id: Optional["capo_signer.types.platform_id.PlatformId"] = None,
        statuses: Optional["capo_signer.types.statuses.Statuses"] = None,
    ) -> "AsyncIterator[capo_signer.types.list_signing_profiles_response.ListSigningProfilesResponse]":
        _token = next_token
        while True:
            _response = await self.list_signing_profiles(
                config_overrides=config_overrides,
                include_canceled=include_canceled,
                max_results=max_results,
                next_token=_token,
                platform_id=platform_id,
                statuses=statuses,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_signer.types.string.String",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> (
        "capo_signer.types.list_tags_for_resource_response.ListTagsForResourceResponse"
    ):
        """<p>Returns a list of the tags associated with a signing profile resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) for the signing profile.</p>

        Raises:
            capo_signer.errors.bad_request_exception.BadRequestException: <p>The request contains invalid parameters for the ARN or tags. This exception also occurs when you call a tagging API on a cancelled signing profile.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.not_found_exception.NotFoundException: <p>The signing profile was not found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_signer._operations.wallaby_service.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_signer.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_signing_profile(
        self,
        *,
        profile_name: "capo_signer.types.profile_name.ProfileName",
        platform_id: "capo_signer.types.platform_id.PlatformId",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        signing_material: Optional[
            "capo_signer.types.signing_material.SigningMaterial"
        ] = None,
        signature_validity_period: Optional[
            "capo_signer.types.signature_validity_period.SignatureValidityPeriod"
        ] = None,
        overrides: Optional[
            "capo_signer.types.signing_platform_overrides.SigningPlatformOverrides"
        ] = None,
        signing_parameters: Optional[
            "capo_signer.types.signing_parameters.SigningParameters"
        ] = None,
        tags: Optional["capo_signer.types.tag_map.TagMap"] = None,
    ) -> "capo_signer.types.put_signing_profile_response.PutSigningProfileResponse":
        """<p>Creates a signing profile. A signing profile is a code-signing template that can be used to carry out a pre-defined signing job. </p>

        Args:
            profile_name (str): <p>The name of the signing profile to be created.</p>
            signing_material (capo_signer.types.signing_material.SigningMaterial, optional): <p>The AWS Certificate Manager certificate that will be used to sign code with the new signing profile.</p>
            signature_validity_period (capo_signer.types.signature_validity_period.SignatureValidityPeriod, optional): <p>The default validity period override for any signature generated using this signing profile. If unspecified, the default is 135 months.</p>
            platform_id (str): <p>The ID of the signing platform to be created.</p>
            overrides (capo_signer.types.signing_platform_overrides.SigningPlatformOverrides, optional): <p>A subfield of <code>platform</code>. This specifies any different configuration options that you want to apply to the chosen platform (such as a different <code>hash-algorithm</code> or <code>signing-algorithm</code>).</p>
            signing_parameters (dict[str, str], optional): <p>Map of key-value pairs for signing. These can include any information that you want to use during signing.</p>
            tags (dict[str, str], optional): <p>Tags to be associated with the signing profile that is being created.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.put_signing_profile_request.PutSigningProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.put_signing_profile_response.PutSigningProfileResponse"
        ]:
            import capo_signer._operations.wallaby_service.put_signing_profile

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.put_signing_profile.async_put_signing_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutSigningProfile")
        )
        input_: capo_signer.types.put_signing_profile_request.PutSigningProfileRequest = {
            "profile_name": profile_name,
            "platform_id": platform_id,
        }
        if signing_material is not None:
            input_["signing_material"] = signing_material
        if signature_validity_period is not None:
            input_["signature_validity_period"] = signature_validity_period
        if overrides is not None:
            input_["overrides"] = overrides
        if signing_parameters is not None:
            input_["signing_parameters"] = signing_parameters
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def remove_profile_permission(
        self,
        *,
        profile_name: "capo_signer.types.profile_name.ProfileName",
        revision_id: "capo_signer.types.string.String",
        statement_id: "capo_signer.types.string.String",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> "capo_signer.types.remove_profile_permission_response.RemoveProfilePermissionResponse":
        """<p>Removes cross-account permissions from a signing profile.</p>

        Args:
            profile_name (str): <p>A human-readable name for the signing profile with permissions to be removed.</p>
            revision_id (str): <p>An identifier for the current revision of the signing profile permissions.</p>
            statement_id (str): <p>A unique identifier for the cross-account permissions statement.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.conflict_exception.ConflictException: <p>The resource encountered a conflicting state.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.remove_profile_permission_request.RemoveProfilePermissionRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.remove_profile_permission_response.RemoveProfilePermissionResponse"
        ]:
            import capo_signer._operations.wallaby_service.remove_profile_permission

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.remove_profile_permission.async_remove_profile_permission(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RemoveProfilePermission")
        )
        input_: capo_signer.types.remove_profile_permission_request.RemoveProfilePermissionRequest = {
            "profile_name": profile_name,
            "revision_id": revision_id,
            "statement_id": statement_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_signature(
        self,
        *,
        job_id: "capo_signer.types.job_id.JobId",
        reason: "capo_signer.types.revocation_reason_string.RevocationReasonString",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        job_owner: Optional["capo_signer.types.account_id.AccountId"] = None,
    ) -> None:
        """<p>Changes the state of a signing job to <code>REVOKED</code>. This indicates that the signature is no longer valid.</p>

        Args:
            job_id (str): <p>ID of the signing job to be revoked.</p>
            job_owner (str, optional): <p>AWS account ID of the job owner.</p>
            reason (str): <p>The reason for revoking the signing job.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.revoke_signature_request.RevokeSignatureRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_signer._operations.wallaby_service.revoke_signature

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.revoke_signature.async_revoke_signature(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeSignature")
        )
        input_: capo_signer.types.revoke_signature_request.RevokeSignatureRequest = {
            "job_id": job_id,
            "reason": reason,
        }
        if job_owner is not None:
            input_["job_owner"] = job_owner

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_signing_profile(
        self,
        *,
        profile_name: "capo_signer.types.profile_name.ProfileName",
        profile_version: "capo_signer.types.profile_version.ProfileVersion",
        reason: "capo_signer.types.revocation_reason_string.RevocationReasonString",
        effective_time: "capo_signer.types.timestamp.Timestamp",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> None:
        """<p>Changes the state of a signing profile to <code>REVOKED</code>. This indicates that signatures generated using the signing profile after an effective start date are no longer valid. A revoked profile is still viewable with the <code>ListSigningProfiles</code> operation, but it cannot perform new signing jobs. See <a href="https://docs.aws.amazon.com/signer/latest/developerguide/retention.html">Data Retention</a> for more information on scheduled deletion of a revoked signing profile. </p>

        Args:
            profile_name (str): <p>The name of the signing profile to be revoked.</p>
            profile_version (str): <p>The version of the signing profile to be revoked.</p>
            reason (str): <p>The reason for revoking a signing profile.</p>
            effective_time (datetime.datetime): <p>A timestamp for when revocation of a Signing Profile should become effective. Signatures generated using the signing profile after this timestamp are not trusted.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.revoke_signing_profile_request.RevokeSigningProfileRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_signer._operations.wallaby_service.revoke_signing_profile

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.revoke_signing_profile.async_revoke_signing_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeSigningProfile")
        )
        input_: capo_signer.types.revoke_signing_profile_request.RevokeSigningProfileRequest = {
            "profile_name": profile_name,
            "profile_version": profile_version,
            "reason": reason,
            "effective_time": effective_time,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def sign_payload(
        self,
        *,
        profile_name: "capo_signer.types.profile_name.ProfileName",
        payload: "capo_signer.types.payload.Payload",
        payload_format: "capo_signer.types.string.String",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        profile_owner: Optional["capo_signer.types.account_id.AccountId"] = None,
    ) -> "capo_signer.types.sign_payload_response.SignPayloadResponse":
        """<p>Signs a binary payload and returns a signature envelope.</p>

        Args:
            profile_name (str): <p>The name of the signing profile.</p>
            profile_owner (str, optional): <p>The AWS account ID of the profile owner.</p>
            payload (bytes): <p>Specifies the object digest (hash) to sign.</p>
            payload_format (str): <p>Payload content type. The single valid type is <code>application/vnd.cncf.notary.payload.v1+json</code>.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.sign_payload_request.SignPayloadRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.sign_payload_response.SignPayloadResponse"
        ]:
            import capo_signer._operations.wallaby_service.sign_payload

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.sign_payload.async_sign_payload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SignPayload")
        )
        input_: capo_signer.types.sign_payload_request.SignPayloadRequest = {
            "profile_name": profile_name,
            "payload": payload,
            "payload_format": payload_format,
        }
        if profile_owner is not None:
            input_["profile_owner"] = profile_owner

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_signing_job(
        self,
        *,
        source: "capo_signer.types.source.Source",
        destination: "capo_signer.types.destination.Destination",
        profile_name: "capo_signer.types.profile_name.ProfileName",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
        client_request_token: Optional[
            "capo_signer.types.client_request_token.ClientRequestToken"
        ] = None,
        profile_owner: Optional["capo_signer.types.account_id.AccountId"] = None,
    ) -> "capo_signer.types.start_signing_job_response.StartSigningJobResponse":
        """<p>Initiates a signing job to be performed on the code provided. Signing jobs are viewable by the <code>ListSigningJobs</code> operation. Note the following requirements: </p> <ul> <li> <p> You must create an Amazon S3 source bucket. For more information, see <a href="http://docs.aws.amazon.com/AmazonS3/latest/gsg/CreatingABucket.html">Creating a Bucket</a> in the <i>Amazon S3 Getting Started Guide</i>. </p> </li> <li> <p>Your S3 source bucket must be version enabled.</p> </li> <li> <p>You must create an S3 destination bucket. AWS Signer uses your S3 destination bucket to write your signed code.</p> </li> <li> <p>You specify the name of the source and destination buckets when calling the <code>StartSigningJob</code> operation.</p> </li> <li> <p>You must ensure the S3 buckets are from the same Region as the signing profile. Cross-Region signing isn't supported.</p> </li> <li> <p>You must also specify a request token that identifies your request to Signer.</p> </li> </ul> <p>You can call the <a>DescribeSigningJob</a> and the <a>ListSigningJobs</a> actions after you call <code>StartSigningJob</code>.</p> <p>For a Java example that shows how to use this action, see <a href="https://docs.aws.amazon.com/signer/latest/developerguide/api-startsigningjob.html">StartSigningJob</a>.</p>

        Args:
            source (capo_signer.types.source.Source): <p>The S3 bucket that contains the object to sign or a BLOB that contains your raw code.</p>
            destination (capo_signer.types.destination.Destination): <p>The S3 bucket in which to save your signed object. The destination contains the name of your bucket and an optional prefix.</p>
            profile_name (str): <p>The name of the signing profile.</p>
            client_request_token (str, optional): <p>String that identifies the signing request. All calls after the first that use this token return the same response as the first call.</p>
            profile_owner (str, optional): <p>The AWS account ID of the signing profile owner.</p>

        Raises:
            capo_signer.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.resource_not_found_exception.ResourceNotFoundException: <p>A specified resource could not be found.</p>
            capo_signer.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p> <p>Instead of this error, <code>TooManyRequestsException</code> should be used.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.validation_exception.ValidationException: <p>You signing certificate could not be validated.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.start_signing_job_request.StartSigningJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.start_signing_job_response.StartSigningJobResponse"
        ]:
            import capo_signer._operations.wallaby_service.start_signing_job

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.start_signing_job.async_start_signing_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartSigningJob")
        )
        input_: capo_signer.types.start_signing_job_request.StartSigningJobRequest = {
            "source": source,
            "destination": destination,
            "profile_name": profile_name,
            "client_request_token": client_request_token
            if client_request_token is not None
            else str(uuid.uuid4()),
        }
        if profile_owner is not None:
            input_["profile_owner"] = profile_owner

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
        resource_arn: "capo_signer.types.string.String",
        tags: "capo_signer.types.tag_map.TagMap",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> "capo_signer.types.tag_resource_response.TagResourceResponse":
        """<p>Adds one or more tags to a signing profile. Tags are labels that you can use to identify and organize your AWS resources. Each tag consists of a key and an optional value. To specify the signing profile, use its Amazon Resource Name (ARN). To specify the tag, use a key-value pair.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) for the signing profile.</p>
            tags (dict[str, str]): <p>One or more tags to be associated with the signing profile.</p>

        Raises:
            capo_signer.errors.bad_request_exception.BadRequestException: <p>The request contains invalid parameters for the ARN or tags. This exception also occurs when you call a tagging API on a cancelled signing profile.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.not_found_exception.NotFoundException: <p>The signing profile was not found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_signer._operations.wallaby_service.tag_resource

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_signer.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_signer.types.string.String",
        tag_keys: "capo_signer.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncsignerClientConfig] = None,
    ) -> "capo_signer.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes one or more tags from a signing profile. To remove the tags, specify a list of tag keys.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) for the signing profile.</p>
            tag_keys (list[str]): <p>A list of tag keys to be removed from the signing profile.</p>

        Raises:
            capo_signer.errors.bad_request_exception.BadRequestException: <p>The request contains invalid parameters for the ARN or tags. This exception also occurs when you call a tagging API on a cancelled signing profile.</p>
            capo_signer.errors.internal_service_error_exception.InternalServiceErrorException: <p>An internal error occurred.</p>
            capo_signer.errors.not_found_exception.NotFoundException: <p>The signing profile was not found.</p>
            capo_signer.errors.too_many_requests_exception.TooManyRequestsException: <p>The allowed number of job-signing requests has been exceeded.</p> <p>This error supersedes the error <code>ThrottlingException</code>.</p>
            capo_signer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_signer.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_signer.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_signer._operations.wallaby_service.untag_resource

            (
                output,
                http_response,
            ) = await capo_signer._operations.wallaby_service.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_signer.types.untag_resource_request.UntagResourceRequest = {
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

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
