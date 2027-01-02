"""Generated from Smithy shape ``com.amazonaws.route53profiles#Route53Profiles``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_route53profiles._auth._signers
import capo_route53profiles._auth._sigv4
from capo_route53profiles._auth._identity import Credentials
from capo_route53profiles._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_route53profiles._auth._zapros_handler import AuthMiddleware
from capo_route53profiles._pagination import resolve_path as _resolve_path
from capo_route53profiles._services._aws_config import aaws_config
from capo_route53profiles._services._pipeline import (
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
    import capo_route53profiles.types.arn
    import capo_route53profiles.types.associate_profile_request
    import capo_route53profiles.types.associate_profile_response
    import capo_route53profiles.types.associate_resource_to_profile_request
    import capo_route53profiles.types.associate_resource_to_profile_response
    import capo_route53profiles.types.create_profile_request
    import capo_route53profiles.types.create_profile_response
    import capo_route53profiles.types.creator_request_id
    import capo_route53profiles.types.delete_profile_request
    import capo_route53profiles.types.delete_profile_response
    import capo_route53profiles.types.disassociate_profile_request
    import capo_route53profiles.types.disassociate_profile_response
    import capo_route53profiles.types.disassociate_resource_from_profile_request
    import capo_route53profiles.types.disassociate_resource_from_profile_response
    import capo_route53profiles.types.get_profile_association_request
    import capo_route53profiles.types.get_profile_association_response
    import capo_route53profiles.types.get_profile_request
    import capo_route53profiles.types.get_profile_resource_association_request
    import capo_route53profiles.types.get_profile_resource_association_response
    import capo_route53profiles.types.get_profile_response
    import capo_route53profiles.types.list_profile_associations_request
    import capo_route53profiles.types.list_profile_associations_response
    import capo_route53profiles.types.list_profile_resource_associations_request
    import capo_route53profiles.types.list_profile_resource_associations_response
    import capo_route53profiles.types.list_profiles_request
    import capo_route53profiles.types.list_profiles_response
    import capo_route53profiles.types.list_tags_for_resource_request
    import capo_route53profiles.types.list_tags_for_resource_response
    import capo_route53profiles.types.max_results
    import capo_route53profiles.types.name
    import capo_route53profiles.types.next_token
    import capo_route53profiles.types.priority
    import capo_route53profiles.types.profile_association
    import capo_route53profiles.types.profile_resource_association
    import capo_route53profiles.types.profile_summary
    import capo_route53profiles.types.resource_id
    import capo_route53profiles.types.resource_properties
    import capo_route53profiles.types.string
    import capo_route53profiles.types.tag_key_list
    import capo_route53profiles.types.tag_list
    import capo_route53profiles.types.tag_map
    import capo_route53profiles.types.tag_resource_request
    import capo_route53profiles.types.tag_resource_response
    import capo_route53profiles.types.untag_resource_request
    import capo_route53profiles.types.untag_resource_response
    import capo_route53profiles.types.update_profile_association_request
    import capo_route53profiles.types.update_profile_association_response
    import capo_route53profiles.types.update_profile_resource_association_request
    import capo_route53profiles.types.update_profile_resource_association_response


class AsyncRoute53ProfilesClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncRoute53ProfilesClient:
    """A client for the ``Route53Profiles`` service.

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
        self._config = AsyncRoute53ProfilesClientConfig(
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
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncRoute53ProfilesClientConfig = config_overrides or {}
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

    async def associate_profile(
        self,
        *,
        profile_id: "capo_route53profiles.types.resource_id.ResourceId",
        resource_id: "capo_route53profiles.types.resource_id.ResourceId",
        name: "capo_route53profiles.types.name.Name",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        tags: Optional["capo_route53profiles.types.tag_list.TagList"] = None,
        priority: Optional["capo_route53profiles.types.priority.Priority"] = None,
    ) -> (
        "capo_route53profiles.types.associate_profile_response.AssociateProfileResponse"
    ):
        """<p> Associates a Route 53 Profiles profile with a VPC. A VPC can have up to two Profile associations. A Profile can be associated with up to 1,000 VPCs, and you can request a higher quota for the number of VPCs. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html#limits-api-entities-route53-profiles">Quotas on Route 53 Profiles</a>. </p> <p> Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest <code>Priority</code> value. If the VPC has no other Profile associations, you can omit <code>Priority</code>, and the association gets priority 100. When the VPC already has a Profile association, you must specify a <code>Priority</code>, and each Profile association for the VPC must have a unique priority. To change the priority of an existing association, use <code>UpdateProfileAssociation</code>. </p> <p>The request fails with a <code>ValidationException</code> in these cases:</p> <ul> <li> <p>You omit <code>Priority</code>, and the VPC already has a Profile association.</p> </li> <li> <p>Another Profile association for the VPC already uses the priority that you specify.</p> </li> <li> <p>The priority is outside the range 100–9900.</p> </li> <li> <p>The Profile is already associated with the VPC, and you specify a different <code>Name</code> or <code>Priority</code>. To change the priority, use <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53profiles_UpdateProfileAssociation.html">UpdateProfileAssociation</a>.</p> </li> </ul> <p> The request fails with a <code>LimitExceededException</code> if the VPC already has the maximum number of Profile associations. </p>

        Args:
            profile_id (str): <p> ID of the Profile. </p>
            resource_id (str): <p> The ID of the VPC. </p>
            name (str): <p> A name for the association. </p>
            tags (list[capo_route53profiles.types.tag.Tag], optional): <p> A list of the tag keys and values that you want to identify the Profile association. </p>
            priority (int, optional): <p> The priority of the Profile association. Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest value. </p> <p> When the VPC already has a Profile association, you must specify a priority that no other Profile association for the VPC uses. If you omit the priority for the first association with a VPC, the association gets priority 100. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.conflict_exception.ConflictException: <p> The request you submitted conflicts with an existing request. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.limit_exceeded_exception.LimitExceededException: <p> The request caused one or more limits to be exceeded. </p>
            capo_route53profiles.errors.resource_exists_exception.ResourceExistsException: <p> The resource you are trying to associate, has already been associated. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.associate_profile_request.AssociateProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.associate_profile_response.AssociateProfileResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.associate_profile

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.associate_profile.async_associate_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateProfile")
        )
        input_: capo_route53profiles.types.associate_profile_request.AssociateProfileRequest = {
            "profile_id": profile_id,
            "resource_id": resource_id,
            "name": name,
        }
        if tags is not None:
            input_["tags"] = tags
        if priority is not None:
            input_["priority"] = priority

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_resource_to_profile(
        self,
        *,
        profile_id: "capo_route53profiles.types.resource_id.ResourceId",
        resource_arn: "capo_route53profiles.types.arn.Arn",
        name: "capo_route53profiles.types.name.Name",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        resource_properties: Optional[
            "capo_route53profiles.types.resource_properties.ResourceProperties"
        ] = None,
    ) -> "capo_route53profiles.types.associate_resource_to_profile_response.AssociateResourceToProfileResponse":
        """<p> Associates a DNS resource configuration to a Route 53 Profile. </p>

        Args:
            profile_id (str): <p> ID of the Profile. </p>
            resource_arn (str): <p> Amazon resource number, ARN, of the resource to associate. Either a private hosted zone, DNS Firewall rule group, Resolver rule, or an interface VPC endpoint. </p>
            name (str): <p> Name for the resource association. </p>
            resource_properties (str, optional): <p> If you are adding a DNS Firewall rule group, include also a priority. The priority indicates the processing order for the rule groups, starting with the priority assinged the lowest value. </p> <p>The allowed values for priority are between 100 and 9900.</p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.conflict_exception.ConflictException: <p> The request you submitted conflicts with an existing request. </p>
            capo_route53profiles.errors.internal_service_error_exception.InternalServiceErrorException: <p> An internal server error occured. Retry your request. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.limit_exceeded_exception.LimitExceededException: <p> The request caused one or more limits to be exceeded. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.associate_resource_to_profile_request.AssociateResourceToProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.associate_resource_to_profile_response.AssociateResourceToProfileResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.associate_resource_to_profile

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.associate_resource_to_profile.async_associate_resource_to_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateResourceToProfile")
        )
        input_: capo_route53profiles.types.associate_resource_to_profile_request.AssociateResourceToProfileRequest = {
            "profile_id": profile_id,
            "resource_arn": resource_arn,
            "name": name,
        }
        if resource_properties is not None:
            input_["resource_properties"] = resource_properties

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_profile(
        self,
        *,
        name: "capo_route53profiles.types.name.Name",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        client_token: Optional[
            "capo_route53profiles.types.creator_request_id.CreatorRequestId"
        ] = None,
        tags: Optional["capo_route53profiles.types.tag_list.TagList"] = None,
    ) -> "capo_route53profiles.types.create_profile_response.CreateProfileResponse":
        """<p> Creates an empty Route 53 Profile. </p>

        Args:
            name (str): <p> A name for the Profile. </p>
            client_token (str, optional): <p> <code>ClientToken</code> is an idempotency token that ensures a call to <code>CreateProfile</code> completes only once. You choose the value to pass. For example, an issue might prevent you from getting a response from <code>CreateProfile</code>. In this case, safely retry your call to <code>CreateProfile</code> by using the same <code>CreateProfile</code> parameter value. </p>
            tags (list[capo_route53profiles.types.tag.Tag], optional): <p> A list of the tag keys and values that you want to associate with the Route 53 Profile. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.limit_exceeded_exception.LimitExceededException: <p> The request caused one or more limits to be exceeded. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.create_profile_request.CreateProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.create_profile_response.CreateProfileResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.create_profile

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.create_profile.async_create_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProfile")
        )
        input_: capo_route53profiles.types.create_profile_request.CreateProfileRequest = {
            "name": name,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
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

    async def delete_profile(
        self,
        *,
        profile_id: "capo_route53profiles.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
    ) -> "capo_route53profiles.types.delete_profile_response.DeleteProfileResponse":
        """<p> Deletes the specified Route 53 Profile. Before you can delete a profile, you must first disassociate it from all VPCs. </p>

        Args:
            profile_id (str): <p> The ID of the Profile that you want to delete. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.conflict_exception.ConflictException: <p> The request you submitted conflicts with an existing request. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.delete_profile_request.DeleteProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.delete_profile_response.DeleteProfileResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.delete_profile

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.delete_profile.async_delete_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProfile")
        )
        input_: capo_route53profiles.types.delete_profile_request.DeleteProfileRequest = {
            "profile_id": profile_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_profile(
        self,
        *,
        profile_id: "capo_route53profiles.types.resource_id.ResourceId",
        resource_id: "capo_route53profiles.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
    ) -> "capo_route53profiles.types.disassociate_profile_response.DisassociateProfileResponse":
        """<p> Dissociates a specified Route 53 Profile from the specified VPC. </p>

        Args:
            profile_id (str): <p> ID of the Profile. </p>
            resource_id (str): <p> The ID of the VPC. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.limit_exceeded_exception.LimitExceededException: <p> The request caused one or more limits to be exceeded. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.disassociate_profile_request.DisassociateProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.disassociate_profile_response.DisassociateProfileResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.disassociate_profile

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.disassociate_profile.async_disassociate_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateProfile")
        )
        input_: capo_route53profiles.types.disassociate_profile_request.DisassociateProfileRequest = {
            "profile_id": profile_id,
            "resource_id": resource_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_resource_from_profile(
        self,
        *,
        profile_id: "capo_route53profiles.types.resource_id.ResourceId",
        resource_arn: "capo_route53profiles.types.arn.Arn",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
    ) -> "capo_route53profiles.types.disassociate_resource_from_profile_response.DisassociateResourceFromProfileResponse":
        """<p> Dissoaciated a specified resource, from the Route 53 Profile. </p>

        Args:
            profile_id (str): <p> The ID of the Profile. </p>
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.conflict_exception.ConflictException: <p> The request you submitted conflicts with an existing request. </p>
            capo_route53profiles.errors.internal_service_error_exception.InternalServiceErrorException: <p> An internal server error occured. Retry your request. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.limit_exceeded_exception.LimitExceededException: <p> The request caused one or more limits to be exceeded. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.disassociate_resource_from_profile_request.DisassociateResourceFromProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.disassociate_resource_from_profile_response.DisassociateResourceFromProfileResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.disassociate_resource_from_profile

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.disassociate_resource_from_profile.async_disassociate_resource_from_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateResourceFromProfile")
        )
        input_: capo_route53profiles.types.disassociate_resource_from_profile_request.DisassociateResourceFromProfileRequest = {
            "profile_id": profile_id,
            "resource_arn": resource_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_profile(
        self,
        *,
        profile_id: "capo_route53profiles.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
    ) -> "capo_route53profiles.types.get_profile_response.GetProfileResponse":
        """<p> Returns information about a specified Route 53 Profile, such as whether whether the Profile is shared, and the current status of the Profile. </p>

        Args:
            profile_id (str): <p> ID of the Profile. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.get_profile_request.GetProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.get_profile_response.GetProfileResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.get_profile

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.get_profile.async_get_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProfile")
        )
        input_: capo_route53profiles.types.get_profile_request.GetProfileRequest = {
            "profile_id": profile_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_profile_association(
        self,
        *,
        profile_association_id: "capo_route53profiles.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
    ) -> "capo_route53profiles.types.get_profile_association_response.GetProfileAssociationResponse":
        """<p> Retrieves a Route 53 Profile association for a VPC. A VPC can have up to two Profile associations, and a Profile can be associated with up to 1,000 VPCs. </p>

        Args:
            profile_association_id (str): <p> The identifier of the association you want to get information about. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.get_profile_association_request.GetProfileAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.get_profile_association_response.GetProfileAssociationResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.get_profile_association

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.get_profile_association.async_get_profile_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProfileAssociation")
        )
        input_: capo_route53profiles.types.get_profile_association_request.GetProfileAssociationRequest = {
            "profile_association_id": profile_association_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_profile_resource_association(
        self,
        *,
        profile_resource_association_id: "capo_route53profiles.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
    ) -> "capo_route53profiles.types.get_profile_resource_association_response.GetProfileResourceAssociationResponse":
        """<p> Returns information about a specified Route 53 Profile resource association. </p>

        Args:
            profile_resource_association_id (str): <p> The ID of the profile resource association that you want to get information about. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.get_profile_resource_association_request.GetProfileResourceAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.get_profile_resource_association_response.GetProfileResourceAssociationResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.get_profile_resource_association

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.get_profile_resource_association.async_get_profile_resource_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProfileResourceAssociation")
        )
        input_: capo_route53profiles.types.get_profile_resource_association_request.GetProfileResourceAssociationRequest = {
            "profile_resource_association_id": profile_resource_association_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_profile_associations(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        resource_id: Optional[
            "capo_route53profiles.types.resource_id.ResourceId"
        ] = None,
        profile_id: Optional[
            "capo_route53profiles.types.resource_id.ResourceId"
        ] = None,
        max_results: Optional[
            "capo_route53profiles.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_route53profiles.types.next_token.NextToken"] = None,
    ) -> "capo_route53profiles.types.list_profile_associations_response.ListProfileAssociationsResponse":
        """<p> Lists all the VPCs that the specified Route 53 Profile is associated with. </p>

        Args:
            resource_id (str, optional): <p> ID of the VPC. </p>
            profile_id (str, optional): <p> ID of the Profile. </p>
            max_results (int, optional): <p> The maximum number of objects that you want to return for this request. If more objects are available, in the response, a <code>NextToken</code> value, which you can use in a subsequent call to get the next batch of objects, is provided.</p> <p> If you don't specify a value for <code>MaxResults</code>, up to 100 objects are returned. </p>
            next_token (str, optional): <p> For the first call to this list request, omit this value. </p> <p>When you request a list of objects, at most the number of objects specified by <code>MaxResults</code> is returned. If more objects are available for retrieval, a <code>NextToken</code> value is returned in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request.</p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.invalid_next_token_exception.InvalidNextTokenException: <p> The <code>NextToken</code> you provided isn;t valid. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.list_profile_associations_request.ListProfileAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.list_profile_associations_response.ListProfileAssociationsResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.list_profile_associations

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.list_profile_associations.async_list_profile_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProfileAssociations")
        )
        input_: capo_route53profiles.types.list_profile_associations_request.ListProfileAssociationsRequest = {}
        if resource_id is not None:
            input_["resource_id"] = resource_id
        if profile_id is not None:
            input_["profile_id"] = profile_id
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

    async def iter_list_profile_associations(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        resource_id: Optional[
            "capo_route53profiles.types.resource_id.ResourceId"
        ] = None,
        profile_id: Optional[
            "capo_route53profiles.types.resource_id.ResourceId"
        ] = None,
        max_results: Optional[
            "capo_route53profiles.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_route53profiles.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_route53profiles.types.profile_association.ProfileAssociation]":
        _token = next_token
        while True:
            _response = await self.list_profile_associations(
                config_overrides=config_overrides,
                resource_id=resource_id,
                profile_id=profile_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("profile_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_profile_resource_associations(
        self,
        *,
        profile_id: "capo_route53profiles.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        resource_type: Optional["capo_route53profiles.types.string.String"] = None,
        resource_arn: Optional["capo_route53profiles.types.arn.Arn"] = None,
        max_results: Optional[
            "capo_route53profiles.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_route53profiles.types.next_token.NextToken"] = None,
    ) -> "capo_route53profiles.types.list_profile_resource_associations_response.ListProfileResourceAssociationsResponse":
        """<p> Lists all the resource associations for the specified Route 53 Profile. </p>

        Args:
            profile_id (str): <p> The ID of the Profile. </p>
            resource_type (str, optional): <p> ID of a resource if you want information on only one type. </p>
            resource_arn (str, optional): <p> The Amazon Resource Name (ARN) of a resource. If you specify this parameter, only the association with that resource is returned. </p>
            max_results (int, optional): <p> The maximum number of objects that you want to return for this request. If more objects are available, in the response, a <code>NextToken</code> value, which you can use in a subsequent call to get the next batch of objects, is provided.</p> <p> If you don't specify a value for <code>MaxResults</code>, up to 100 objects are returned. </p>
            next_token (str, optional): <p> For the first call to this list request, omit this value. </p> <p>When you request a list of objects, at most the number of objects specified by <code>MaxResults</code> is returned. If more objects are available for retrieval, a <code>NextToken</code> value is returned in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request.</p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.internal_service_error_exception.InternalServiceErrorException: <p> An internal server error occured. Retry your request. </p>
            capo_route53profiles.errors.invalid_next_token_exception.InvalidNextTokenException: <p> The <code>NextToken</code> you provided isn;t valid. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.list_profile_resource_associations_request.ListProfileResourceAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.list_profile_resource_associations_response.ListProfileResourceAssociationsResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.list_profile_resource_associations

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.list_profile_resource_associations.async_list_profile_resource_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProfileResourceAssociations")
        )
        input_: capo_route53profiles.types.list_profile_resource_associations_request.ListProfileResourceAssociationsRequest = {
            "profile_id": profile_id
        }
        if resource_type is not None:
            input_["resource_type"] = resource_type
        if resource_arn is not None:
            input_["resource_arn"] = resource_arn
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

    async def iter_list_profile_resource_associations(
        self,
        *,
        profile_id: "capo_route53profiles.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        resource_type: Optional["capo_route53profiles.types.string.String"] = None,
        resource_arn: Optional["capo_route53profiles.types.arn.Arn"] = None,
        max_results: Optional[
            "capo_route53profiles.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_route53profiles.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_route53profiles.types.profile_resource_association.ProfileResourceAssociation]":
        _token = next_token
        while True:
            _response = await self.list_profile_resource_associations(
                config_overrides=config_overrides,
                profile_id=profile_id,
                resource_type=resource_type,
                resource_arn=resource_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("profile_resource_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_profiles(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        max_results: Optional[
            "capo_route53profiles.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_route53profiles.types.next_token.NextToken"] = None,
    ) -> "capo_route53profiles.types.list_profiles_response.ListProfilesResponse":
        """<p> Lists all the Route 53 Profiles associated with your Amazon Web Services account. </p>

        Args:
            max_results (int, optional): <p> The maximum number of objects that you want to return for this request. If more objects are available, in the response, a <code>NextToken</code> value, which you can use in a subsequent call to get the next batch of objects, is provided.</p> <p> If you don't specify a value for <code>MaxResults</code>, up to 100 objects are returned. </p>
            next_token (str, optional): <p> For the first call to this list request, omit this value. </p> <p>When you request a list of objects, at most the number of objects specified by <code>MaxResults</code> is returned. If more objects are available for retrieval, a <code>NextToken</code> value is returned in the response. To retrieve the next batch of objects, use the token that was returned for the prior request in your next request.</p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.invalid_next_token_exception.InvalidNextTokenException: <p> The <code>NextToken</code> you provided isn;t valid. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.list_profiles_request.ListProfilesRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.list_profiles_response.ListProfilesResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.list_profiles

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.list_profiles.async_list_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProfiles")
        )
        input_: capo_route53profiles.types.list_profiles_request.ListProfilesRequest = {}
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

    async def iter_list_profiles(
        self,
        *,
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        max_results: Optional[
            "capo_route53profiles.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_route53profiles.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_route53profiles.types.profile_summary.ProfileSummary]":
        _token = next_token
        while True:
            _response = await self.list_profiles(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("profile_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_route53profiles.types.arn.Arn",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
    ) -> "capo_route53profiles.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p> Lists the tags that you associated with the specified resource. </p>

        Args:
            resource_arn (str): <p> The Amazon Resource Name (ARN) for the resource that you want to list the tags for. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.conflict_exception.ConflictException: <p> The request you submitted conflicts with an existing request. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_route53profiles.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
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
        resource_arn: "capo_route53profiles.types.arn.Arn",
        tags: "capo_route53profiles.types.tag_map.TagMap",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
    ) -> "capo_route53profiles.types.tag_resource_response.TagResourceResponse":
        """<p> Adds one or more tags to a specified resource. </p>

        Args:
            resource_arn (str): <p> The Amazon Resource Name (ARN) for the resource that you want to add tags to. </p>
            tags (dict[str, str]): <p> The tags that you want to add to the specified resource. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.tag_resource

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_route53profiles.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_route53profiles.types.arn.Arn",
        tag_keys: "capo_route53profiles.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
    ) -> "capo_route53profiles.types.untag_resource_response.UntagResourceResponse":
        """<p> Removes one or more tags from a specified resource. </p>

        Args:
            resource_arn (str): <p> The Amazon Resource Name (ARN) for the resource that you want to remove tags from. </p>
            tag_keys (list[str]): <p> The tags that you want to remove to the specified resource. </p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.conflict_exception.ConflictException: <p> The request you submitted conflicts with an existing request. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.untag_resource

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_route53profiles.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_profile_association(
        self,
        *,
        profile_association_id: "capo_route53profiles.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        name: Optional["capo_route53profiles.types.name.Name"] = None,
        priority: Optional["capo_route53profiles.types.priority.Priority"] = None,
    ) -> "capo_route53profiles.types.update_profile_association_response.UpdateProfileAssociationResponse":
        """<p> Updates the name or priority of the specified Route 53 Profile association with a VPC. Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest value. Only the account that created the association can update it. </p> <p> When you change the priority, the association status is <code>UPDATING</code> until the change propagates, and then <code>COMPLETE</code>. While the status is <code>UPDATING</code>, Route 53 VPC Resolver might still use the previous priority for some queries. When the status is <code>COMPLETE</code>, the new priority applies to all queries from the VPC. </p> <p> The request fails with a <code>ValidationException</code> if another Profile association for the VPC already uses the priority that you specify, or if the priority is outside the range 100–9900. </p> <p> You can update an association whose status is <code>CREATING</code>, <code>UPDATING</code>, or <code>COMPLETE</code>. The request fails with a <code>ConflictException</code> if the association status is <code>DELETING</code>, <code>DELETED</code>, or <code>FAILED</code>, or if the account that owns the association is inactive. </p>

        Args:
            profile_association_id (str): <p> The ID of the Profile association to update. </p>
            name (str, optional): <p> The name of the Profile association. </p>
            priority (int, optional): <p> The new priority of the Profile association. Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest value. </p> <p>The priority must be unique among the Profile associations for the VPC.</p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.conflict_exception.ConflictException: <p> The request you submitted conflicts with an existing request. </p>
            capo_route53profiles.errors.internal_service_error_exception.InternalServiceErrorException: <p> An internal server error occured. Retry your request. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.limit_exceeded_exception.LimitExceededException: <p> The request caused one or more limits to be exceeded. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.update_profile_association_request.UpdateProfileAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.update_profile_association_response.UpdateProfileAssociationResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.update_profile_association

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.update_profile_association.async_update_profile_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProfileAssociation")
        )
        input_: capo_route53profiles.types.update_profile_association_request.UpdateProfileAssociationRequest = {
            "profile_association_id": profile_association_id
        }
        if name is not None:
            input_["name"] = name
        if priority is not None:
            input_["priority"] = priority

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_profile_resource_association(
        self,
        *,
        profile_resource_association_id: "capo_route53profiles.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncRoute53ProfilesClientConfig] = None,
        name: Optional["capo_route53profiles.types.name.Name"] = None,
        resource_properties: Optional[
            "capo_route53profiles.types.resource_properties.ResourceProperties"
        ] = None,
    ) -> "capo_route53profiles.types.update_profile_resource_association_response.UpdateProfileResourceAssociationResponse":
        """<p> Updates the specified Route 53 Profile resourse association. </p>

        Args:
            profile_resource_association_id (str): <p> ID of the resource association. </p>
            name (str, optional): <p> Name of the resource association. </p>
            resource_properties (str, optional): <p> If you are adding a DNS Firewall rule group, include also a priority. The priority indicates the processing order for the rule groups, starting with the priority assinged the lowest value. </p> <p>The allowed values for priority are between 100 and 9900.</p>

        Raises:
            capo_route53profiles.errors.access_denied_exception.AccessDeniedException: <p> The current account doesn't have the IAM permissions required to perform the specified operation. </p>
            capo_route53profiles.errors.conflict_exception.ConflictException: <p> The request you submitted conflicts with an existing request. </p>
            capo_route53profiles.errors.internal_service_error_exception.InternalServiceErrorException: <p> An internal server error occured. Retry your request. </p>
            capo_route53profiles.errors.invalid_parameter_exception.InvalidParameterException: <p> One or more parameters in this request are not valid. </p>
            capo_route53profiles.errors.limit_exceeded_exception.LimitExceededException: <p> The request caused one or more limits to be exceeded. </p>
            capo_route53profiles.errors.resource_not_found_exception.ResourceNotFoundException: <p> The resource you are associating is not found. </p>
            capo_route53profiles.errors.throttling_exception.ThrottlingException: <p> The request was throttled. Try again in a few minutes. </p>
            capo_route53profiles.errors.validation_exception.ValidationException: <p> You have provided an invalid command. </p>
            capo_route53profiles.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_route53profiles.types.update_profile_resource_association_request.UpdateProfileResourceAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_route53profiles.types.update_profile_resource_association_response.UpdateProfileResourceAssociationResponse"
        ]:
            import capo_route53profiles._operations.route53_profiles.update_profile_resource_association

            (
                output,
                http_response,
            ) = await capo_route53profiles._operations.route53_profiles.update_profile_resource_association.async_update_profile_resource_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProfileResourceAssociation")
        )
        input_: capo_route53profiles.types.update_profile_resource_association_request.UpdateProfileResourceAssociationRequest = {
            "profile_resource_association_id": profile_resource_association_id
        }
        if name is not None:
            input_["name"] = name
        if resource_properties is not None:
            input_["resource_properties"] = resource_properties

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
