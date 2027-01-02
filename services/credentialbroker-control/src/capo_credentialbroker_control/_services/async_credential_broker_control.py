"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#AWSTesseraControlPlane``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_credentialbroker_control._auth._signers
import capo_credentialbroker_control._auth._sigv4
from capo_credentialbroker_control._async import anysleep
from capo_credentialbroker_control._auth._identity import Credentials
from capo_credentialbroker_control._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_credentialbroker_control._auth._zapros_handler import AuthMiddleware
from capo_credentialbroker_control._pagination import resolve_path as _resolve_path
from capo_credentialbroker_control._resources.aws_tessera_control_plane.credential_provider_pool import (
    AsyncCredentialProviderPool,
)
from capo_credentialbroker_control._services._aws_config import aaws_config
from capo_credentialbroker_control._services._pipeline import (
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
from capo_credentialbroker_control._waiters import path_matches
from capo_credentialbroker_control.errors import (
    ServiceError,
    WaiterFailedError,
    WaiterTimeoutError,
)

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_token
    import capo_credentialbroker_control.types.create_credential_provider_pool_request
    import capo_credentialbroker_control.types.create_credential_provider_pool_response
    import capo_credentialbroker_control.types.create_credential_provider_request
    import capo_credentialbroker_control.types.create_credential_provider_response
    import capo_credentialbroker_control.types.credential_provider_configuration_input
    import capo_credentialbroker_control.types.credential_provider_identifier
    import capo_credentialbroker_control.types.credential_provider_pool_identifier
    import capo_credentialbroker_control.types.credential_provider_pool_summary
    import capo_credentialbroker_control.types.credential_provider_summary
    import capo_credentialbroker_control.types.delete_credential_provider_pool_request
    import capo_credentialbroker_control.types.delete_credential_provider_pool_response
    import capo_credentialbroker_control.types.delete_credential_provider_request
    import capo_credentialbroker_control.types.delete_credential_provider_response
    import capo_credentialbroker_control.types.encryption_configuration
    import capo_credentialbroker_control.types.get_credential_provider_pool_request
    import capo_credentialbroker_control.types.get_credential_provider_pool_response
    import capo_credentialbroker_control.types.get_credential_provider_request
    import capo_credentialbroker_control.types.get_credential_provider_response
    import capo_credentialbroker_control.types.identity_center_configuration
    import capo_credentialbroker_control.types.identity_center_update
    import capo_credentialbroker_control.types.list_credential_provider_pools_request
    import capo_credentialbroker_control.types.list_credential_provider_pools_response
    import capo_credentialbroker_control.types.list_credential_providers_request
    import capo_credentialbroker_control.types.list_credential_providers_response
    import capo_credentialbroker_control.types.list_tags_for_resource_request
    import capo_credentialbroker_control.types.list_tags_for_resource_response
    import capo_credentialbroker_control.types.name_filter
    import capo_credentialbroker_control.types.pagination_token
    import capo_credentialbroker_control.types.pool_name
    import capo_credentialbroker_control.types.provider_name
    import capo_credentialbroker_control.types.provider_type_filter
    import capo_credentialbroker_control.types.resource_arn
    import capo_credentialbroker_control.types.tag_key_list
    import capo_credentialbroker_control.types.tag_map
    import capo_credentialbroker_control.types.tag_resource_request
    import capo_credentialbroker_control.types.tag_resource_response
    import capo_credentialbroker_control.types.untag_resource_request
    import capo_credentialbroker_control.types.untag_resource_response
    import capo_credentialbroker_control.types.update_credential_provider_pool_request
    import capo_credentialbroker_control.types.update_credential_provider_pool_response
    import capo_credentialbroker_control.types.update_credential_provider_request
    import capo_credentialbroker_control.types.update_credential_provider_response


class AsyncCredentialBrokerControlClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncCredentialBrokerControlClient:
    """A client for the ``CredentialBrokerControl`` service.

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
        self._config = AsyncCredentialBrokerControlClientConfig(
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
        self.credential_provider_pool = AsyncCredentialProviderPool(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncCredentialBrokerControlClientConfig = config_overrides or {}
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
        resource_arn: "capo_credentialbroker_control.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists the tags attached to a credential provider pool or a credential provider. Returns an empty map when the resource has no tags.</p>

        Args:
            resource_arn (str): <p>Amazon Resource Name of a taggable resource, either a credential provider pool or a credential provider within a pool.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_credentialbroker_control.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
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
        resource_arn: "capo_credentialbroker_control.types.resource_arn.ResourceArn",
        tags: "capo_credentialbroker_control.types.tag_map.TagMap",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> (
        "capo_credentialbroker_control.types.tag_resource_response.TagResourceResponse"
    ):
        """<p>Adds or replaces tags on a credential provider pool or a credential provider. A key that is already present on the resource has its value overwritten; keys that are not named are left alone. Takes effect immediately.</p> <p>The operation is idempotent.</p>

        Args:
            resource_arn (str): <p>Amazon Resource Name of a taggable resource, either a credential provider pool or a credential provider within a pool.</p>
            tags (dict[str, str]): <p>Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.tag_resource

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_credentialbroker_control.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_credentialbroker_control.types.resource_arn.ResourceArn",
        tag_keys: "capo_credentialbroker_control.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from a credential provider pool or a credential provider. Keys that are not present on the resource are ignored, so removing the same keys twice succeeds. Takes effect immediately.</p> <p>The operation is idempotent.</p>

        Args:
            resource_arn (str): <p>Amazon Resource Name of a taggable resource, either a credential provider pool or a credential provider within a pool.</p>
            tag_keys (list[str]): <p>A list of tag keys. Keys that are not present on the resource are ignored.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.untag_resource

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_credentialbroker_control.types.untag_resource_request.UntagResourceRequest = {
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

    async def create_credential_provider_pool(
        self,
        *,
        name: "capo_credentialbroker_control.types.pool_name.PoolName",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        client_token: Optional[
            "capo_credentialbroker_control.types.client_token.ClientToken"
        ] = None,
        encryption_configuration: Optional[
            "capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        identity_center_configuration: Optional[
            "capo_credentialbroker_control.types.identity_center_configuration.IdentityCenterConfiguration"
        ] = None,
        tags: Optional["capo_credentialbroker_control.types.tag_map.TagMap"] = None,
    ) -> "capo_credentialbroker_control.types.create_credential_provider_pool_response.CreateCredentialProviderPoolResponse":
        """<p>Creates a CredentialProviderPool. The customer provides the pool name; the service generates the pool id and ARN.</p> <p>Creation is asynchronous. The operation returns the pool with a transitional <code>status</code>, and the pool reaches <code>READY</code> or <code>FAILED</code> on its own; poll <code>GetCredentialProviderPool</code> to observe the transition.</p> <p>The encryption configuration you set here governs every credential provider in the pool: a provider encrypts the credentials it caches under the pool's configuration unless it overrides that with a customer managed key of its own. A provider that inherits follows the pool, so setting or changing the pool's key later moves those providers onto the new key, while a provider that set its own key is unaffected.</p> <p> <b>Required permissions:</b> this operation needs additional permissions depending on how you configure the pool. If you associate an IAM Identity Center instance, you also need <code>sso:CreateApplication</code>, <code>sso:PutApplicationAuthenticationMethod</code>, <code>sso:PutApplicationGrant</code>, and <code>sso:PutApplicationAssignmentConfiguration</code>. If you encrypt with a customer managed KMS key, you also need <code>kms:CreateGrant</code> and <code>kms:DescribeKey</code> on that key.</p>

        Args:
            name (str): <p>The name for the credential provider pool. Must be unique among the pools that currently exist in your account. You can change it later with UpdateCredentialProviderPool.</p>
            client_token (str, optional): <p>SDK auto-populates; enables safe retries.</p>
            encryption_configuration (capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration, optional): <p>How cached tokens are encrypted at rest for the providers in this pool. Omit to encrypt with a service-owned key. Each provider in the pool uses this configuration unless it overrides it with a customer managed key of its own.</p>
            identity_center_configuration (capo_credentialbroker_control.types.identity_center_configuration.IdentityCenterConfiguration, optional): <p>Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application.</p>
            tags (dict[str, str], optional): <p>Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using <code>serviceCode</code> and <code>quotaCode</code>, then retry.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.create_credential_provider_pool_request.CreateCredentialProviderPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.create_credential_provider_pool_response.CreateCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.create_credential_provider_pool

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.create_credential_provider_pool.async_create_credential_provider_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.create_credential_provider_pool_request.CreateCredentialProviderPoolRequest = {
            "name": name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if identity_center_configuration is not None:
            input_["identity_center_configuration"] = identity_center_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_credential_provider_pool(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.get_credential_provider_pool_response.GetCredentialProviderPoolResponse":
        """<p>Retrieves a CredentialProviderPool by identifier. The response does not include the pool's tags; call <code>ListTagsForResource</code> for those.</p> <p>This is also the operation to poll while an asynchronous create, update, or delete settles: <code>status</code> reports the transition. Once a delete finishes the pool no longer exists, so this operation returns <code>ResourceNotFoundException</code> rather than a deleted status.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.get_credential_provider_pool_request.GetCredentialProviderPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.get_credential_provider_pool_response.GetCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.get_credential_provider_pool

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.get_credential_provider_pool.async_get_credential_provider_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.get_credential_provider_pool_request.GetCredentialProviderPoolRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_credential_provider_pool_ready(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.get_credential_provider_pool_response.GetCredentialProviderPoolResponse":
        """Poll until an async create or update reaches a terminal lifecycle state.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_credentialbroker_control.types.get_credential_provider_pool_response.GetCredentialProviderPoolResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_credential_provider_pool(  # noqa: F841
                    config_overrides=config_overrides,
                    credential_provider_pool_identifier=credential_provider_pool_identifier,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "READY"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "credential_provider_pool_ready",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "credential_provider_pool_ready", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_credential_provider_pool_deleted(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> ServiceError:
        """Poll until an async delete removes the pool.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_credentialbroker_control.types.get_credential_provider_pool_response.GetCredentialProviderPoolResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_credential_provider_pool(  # noqa: F841
                    config_overrides=config_overrides,
                    credential_provider_pool_identifier=credential_provider_pool_identifier,
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "credential_provider_pool_deleted", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_credential_provider_pool(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        name: Optional["capo_credentialbroker_control.types.pool_name.PoolName"] = None,
        encryption_configuration: Optional[
            "capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        identity_center_update: Optional[
            "capo_credentialbroker_control.types.identity_center_update.IdentityCenterUpdate"
        ] = None,
    ) -> "capo_credentialbroker_control.types.update_credential_provider_pool_response.UpdateCredentialProviderPoolResponse":
        """<p>Updates a CredentialProviderPool. Partial update, only provided fields are modified; omitted fields are left unchanged.</p> <p>The update is applied asynchronously and the operation is idempotent. The operation returns the pool with a transitional <code>status</code>; poll <code>GetCredentialProviderPool</code> to observe the transition.</p> <p> <b>Required permissions:</b> in addition to permission for this operation, the service performs these actions on your behalf, each only when the request calls for it: <code>sso:CreateApplication</code>, <code>sso:PutApplicationAuthenticationMethod</code>, <code>sso:PutApplicationGrant</code>, and <code>sso:PutApplicationAssignmentConfiguration</code> when the request associates an IAM Identity Center instance; <code>sso:DeleteApplication</code> when it disassociates one; and <code>kms:CreateGrant</code>, <code>kms:DescribeKey</code>, <code>kms:GenerateDataKeyWithoutPlaintext</code>, <code>kms:ReEncryptFrom</code>, <code>kms:ReEncryptTo</code>, <code>kms:Encrypt</code>, and <code>kms:Decrypt</code> when it sets or changes a customer managed KMS key, which re-encrypts the pool's stored credentials under that key.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
            name (str, optional): <p>Rename the pool. If provided, MUST be unique within the account; omitting leaves the name unchanged.</p>
            encryption_configuration (capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration, optional): <p>Changes how cached tokens are encrypted at rest for the providers in this pool. Use it to move between a customer managed key and a service-owned key, or to point at a different customer managed key. Omit to leave the current configuration unchanged. Providers that override the pool with a key of their own are unaffected.</p>
            identity_center_update (capo_credentialbroker_control.types.identity_center_update.IdentityCenterUpdate, optional): <p>Identity Center update action. Omit to preserve existing binding.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using <code>serviceCode</code> and <code>quotaCode</code>, then retry.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.update_credential_provider_pool_request.UpdateCredentialProviderPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.update_credential_provider_pool_response.UpdateCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.update_credential_provider_pool

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.update_credential_provider_pool.async_update_credential_provider_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.update_credential_provider_pool_request.UpdateCredentialProviderPoolRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }
        if name is not None:
            input_["name"] = name
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if identity_center_update is not None:
            input_["identity_center_update"] = identity_center_update

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_credential_provider_pool(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.delete_credential_provider_pool_response.DeleteCredentialProviderPoolResponse":
        """<p>Deletes a CredentialProviderPool. Deletion is asynchronous; the pool transitions to DELETING.</p> <p>The operation is idempotent. Poll <code>GetCredentialProviderPool</code> until it returns a resource-not-found error to observe that deletion has finished.</p> <p> <b>Required permissions:</b> in addition to permission for this operation, the service performs <code>sso:DeleteApplication</code> on your behalf, but only when the pool is associated with an IAM Identity Center instance.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.delete_credential_provider_pool_request.DeleteCredentialProviderPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.delete_credential_provider_pool_response.DeleteCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.delete_credential_provider_pool

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.delete_credential_provider_pool.async_delete_credential_provider_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.delete_credential_provider_pool_request.DeleteCredentialProviderPoolRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_credential_provider_pools(
        self,
        *,
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        name_contains: Optional[
            "capo_credentialbroker_control.types.name_filter.NameFilter"
        ] = None,
        next_token: Optional[
            "capo_credentialbroker_control.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_credentialbroker_control.types.list_credential_provider_pools_response.ListCredentialProviderPoolsResponse":
        """<p>Lists the CredentialProviderPools in your account, optionally filtered by name substring. Each entry is a summary that omits the pool's encryption and IAM Identity Center configuration; call <code>GetCredentialProviderPool</code> for a single pool's full detail.</p>

        Args:
            name_contains (str, optional): <p>Return only pools whose name contains this substring. Matching is case-sensitive. Omit to return pools of any name.</p>
            next_token (str, optional): <p>Continues a previous <code>ListCredentialProviderPools</code> call. Set it to the <code>nextToken</code> the previous response returned, passed back unchanged. Valid only when you received a <code>nextToken</code>; there is no dedicated error for a token that is invalid or no longer current, so one is rejected as <code>ValidationException</code>.</p>
            max_results (int, optional): <p>The maximum number of pools to return in one page. The service might return fewer than the number you request even when more results are available, so check <code>nextToken</code> on every response rather than inferring from the number of items returned.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.list_credential_provider_pools_request.ListCredentialProviderPoolsRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.list_credential_provider_pools_response.ListCredentialProviderPoolsResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.list_credential_provider_pools

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.list_credential_provider_pools.async_list_credential_provider_pools(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCredentialProviderPools")
        )
        input_: capo_credentialbroker_control.types.list_credential_provider_pools_request.ListCredentialProviderPoolsRequest = {}
        if name_contains is not None:
            input_["name_contains"] = name_contains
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

    async def iter_list_credential_provider_pools(
        self,
        *,
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        name_contains: Optional[
            "capo_credentialbroker_control.types.name_filter.NameFilter"
        ] = None,
        next_token: Optional[
            "capo_credentialbroker_control.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_credentialbroker_control.types.credential_provider_pool_summary.CredentialProviderPoolSummary]":
        _token = next_token
        while True:
            _response = await self.list_credential_provider_pools(
                config_overrides=config_overrides,
                name_contains=name_contains,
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

    async def create_credential_provider(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        name: "capo_credentialbroker_control.types.provider_name.ProviderName",
        provider_configuration_input: "capo_credentialbroker_control.types.credential_provider_configuration_input.CredentialProviderConfigurationInput",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        client_token: Optional[
            "capo_credentialbroker_control.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_credentialbroker_control.types.tag_map.TagMap"] = None,
    ) -> "capo_credentialbroker_control.types.create_credential_provider_response.CreateCredentialProviderResponse":
        """<p>Creates a CredentialProvider under a parent CredentialProviderPool. The provider type is determined by which member of <code>providerConfigurationInput</code> you set: <code>oauthConfiguration</code> creates an <code>OAUTH</code> provider, <code>apiKeyConfiguration</code> an <code>API_KEY</code> provider. Set exactly one. The operation always returns 202 Accepted.</p> <p>Creation is asynchronous. The provider is returned with a transitional <code>status</code> and reaches <code>READY</code> or <code>FAILED</code> on its own; poll <code>GetCredentialProvider</code> to observe the transition.</p> <p>Credentials this provider caches are encrypted under the parent pool's encryption configuration unless the provider overrides it. Within <code>oauthConfiguration</code>, set <code>providerEncryptionConfiguration</code> to a customer managed key to use that key in place of the pool's, or to <code>inheritFromPool</code> to follow the pool. A provider cannot select service-managed encryption on its own, the only way to use the service-owned key is to inherit it from a pool configured that way. An OAuth provider's response reports which applies in <code>encryptionSource</code>, as <code>INHERITED</code> or <code>PROVIDER_OVERRIDE</code>, alongside the resolved <code>encryptionConfiguration</code>.</p> <p> <b>Required permissions:</b> in addition to permission for this operation, the service performs these actions on your behalf, each only when the request calls for it: <code>secretsmanager:GetSecretValue</code> and <code>secretsmanager:DescribeSecret</code> when the provider references a secret you own; <code>secretsmanager:CreateSecret</code> when you supply the credential value instead, so that the service stores it in a secret it creates; and <code>kms:CreateGrant</code>, <code>kms:DescribeKey</code>, <code>kms:GenerateDataKeyWithoutPlaintext</code>, <code>kms:ReEncryptFrom</code>, <code>kms:ReEncryptTo</code>, <code>kms:Encrypt</code>, and <code>kms:Decrypt</code> when a customer managed KMS key is in use.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
            name (str): <p>The name for the credential provider. Must be unique among the providers that currently exist in the same pool. You can change it later with UpdateCredentialProvider.</p>
            client_token (str, optional): <p>SDK-populated idempotency token for safe retries.</p>
            provider_configuration_input (capo_credentialbroker_control.types.credential_provider_configuration_input.CredentialProviderConfigurationInput): <p>Type-specific input configuration. Exactly one member must be set.</p>
            tags (dict[str, str], optional): <p>Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using <code>serviceCode</code> and <code>quotaCode</code>, then retry.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.create_credential_provider_request.CreateCredentialProviderRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.create_credential_provider_response.CreateCredentialProviderResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.create_credential_provider

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.create_credential_provider.async_create_credential_provider(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_credentialbroker_control.types.create_credential_provider_request.CreateCredentialProviderRequest",
        ) -> dict[str, Any]:
            import capo_credentialbroker_control.types.create_credential_provider_request

            return capo_credentialbroker_control.types.create_credential_provider_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateCredentialProvider", redact_input=_redact_input),
        )
        input_: capo_credentialbroker_control.types.create_credential_provider_request.CreateCredentialProviderRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier,
            "name": name,
            "provider_configuration_input": provider_configuration_input,
        }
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

    async def get_credential_provider(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        credential_provider_identifier: "capo_credentialbroker_control.types.credential_provider_identifier.CredentialProviderIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.get_credential_provider_response.GetCredentialProviderResponse":
        """<p>Retrieves a CredentialProvider of any provider type. Credential material is never returned: the response reports the Amazon Resource Name of the secret holding each credential, not its value. Nor does the response include the provider's tags; call <code>ListTagsForResource</code> for those.</p> <p>This is also the operation to poll while an asynchronous create, update, or delete settles: <code>status</code> reports the transition. Once a delete finishes the provider no longer exists, so this operation returns <code>ResourceNotFoundException</code> rather than a deleted status.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
            credential_provider_identifier (str): <p>Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.get_credential_provider_request.GetCredentialProviderRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.get_credential_provider_response.GetCredentialProviderResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.get_credential_provider

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.get_credential_provider.async_get_credential_provider(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCredentialProvider")
        )
        input_: capo_credentialbroker_control.types.get_credential_provider_request.GetCredentialProviderRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier,
            "credential_provider_identifier": credential_provider_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_credential_provider_ready(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        credential_provider_identifier: "capo_credentialbroker_control.types.credential_provider_identifier.CredentialProviderIdentifier",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.get_credential_provider_response.GetCredentialProviderResponse":
        """Poll until an async create or update reaches a terminal lifecycle state.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
            credential_provider_identifier (str): <p>Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_credentialbroker_control.types.get_credential_provider_response.GetCredentialProviderResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_credential_provider(  # noqa: F841
                    config_overrides=config_overrides,
                    credential_provider_pool_identifier=credential_provider_pool_identifier,
                    credential_provider_identifier=credential_provider_identifier,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "READY"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "credential_provider_ready",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("credential_provider_ready", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_credential_provider_deleted(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        credential_provider_identifier: "capo_credentialbroker_control.types.credential_provider_identifier.CredentialProviderIdentifier",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> ServiceError:
        """Poll until an async delete removes the provider.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
            credential_provider_identifier (str): <p>Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_credentialbroker_control.types.get_credential_provider_response.GetCredentialProviderResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_credential_provider(  # noqa: F841
                    config_overrides=config_overrides,
                    credential_provider_pool_identifier=credential_provider_pool_identifier,
                    credential_provider_identifier=credential_provider_identifier,
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("credential_provider_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def update_credential_provider(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        credential_provider_identifier: "capo_credentialbroker_control.types.credential_provider_identifier.CredentialProviderIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        name: Optional[
            "capo_credentialbroker_control.types.provider_name.ProviderName"
        ] = None,
        provider_configuration_input: Optional[
            "capo_credentialbroker_control.types.credential_provider_configuration_input.CredentialProviderConfigurationInput"
        ] = None,
    ) -> "capo_credentialbroker_control.types.update_credential_provider_response.UpdateCredentialProviderResponse":
        """<p>Updates a CredentialProvider asynchronously. Supply only the fields to change; omitted fields are left unchanged (partial update). The configuration member you set must match the provider's existing type — an update cannot change the provider type.</p> <p>The operation is idempotent. It returns the provider with a transitional <code>status</code>; poll <code>GetCredentialProvider</code> to observe the transition.</p> <p> <b>Required permissions:</b> in addition to permission for this operation, the service performs these actions on your behalf, each only when the request calls for it: <code>secretsmanager:GetSecretValue</code> and <code>secretsmanager:DescribeSecret</code> when the provider references a secret you own; <code>secretsmanager:CreateSecret</code> and <code>secretsmanager:PutSecretValue</code> when you supply the credential value instead, so that the service stores it in a secret it creates or updates; <code>secretsmanager:DeleteSecret</code> when an update leaves a service-created secret no longer needed; and <code>kms:CreateGrant</code>, <code>kms:DescribeKey</code>, <code>kms:GenerateDataKeyWithoutPlaintext</code>, <code>kms:ReEncryptFrom</code>, <code>kms:ReEncryptTo</code>, <code>kms:Encrypt</code>, and <code>kms:Decrypt</code> when a customer managed KMS key is in use.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
            credential_provider_identifier (str): <p>Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider.</p>
            name (str, optional): <p>Rename the provider. If provided, MUST be unique within the pool; omitting leaves the name unchanged.</p>
            provider_configuration_input (capo_credentialbroker_control.types.credential_provider_configuration_input.CredentialProviderConfigurationInput, optional): <p>Type-specific fields to update. Omit to change only the name; within that member, omit any field to leave it unchanged. The member must match the provider's existing type.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.update_credential_provider_request.UpdateCredentialProviderRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.update_credential_provider_response.UpdateCredentialProviderResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.update_credential_provider

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.update_credential_provider.async_update_credential_provider(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_credentialbroker_control.types.update_credential_provider_request.UpdateCredentialProviderRequest",
        ) -> dict[str, Any]:
            import capo_credentialbroker_control.types.update_credential_provider_request

            return capo_credentialbroker_control.types.update_credential_provider_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateCredentialProvider", redact_input=_redact_input),
        )
        input_: capo_credentialbroker_control.types.update_credential_provider_request.UpdateCredentialProviderRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier,
            "credential_provider_identifier": credential_provider_identifier,
        }
        if name is not None:
            input_["name"] = name
        if provider_configuration_input is not None:
            input_["provider_configuration_input"] = provider_configuration_input

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_credential_provider(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        credential_provider_identifier: "capo_credentialbroker_control.types.credential_provider_identifier.CredentialProviderIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.delete_credential_provider_response.DeleteCredentialProviderResponse":
        """<p>Accepts an asynchronous request to delete a CredentialProvider of any provider type.</p> <p>The operation is idempotent. Poll <code>GetCredentialProvider</code> until it returns a resource-not-found error to observe that deletion has finished.</p> <p> <b>Required permissions:</b> in addition to permission for this operation, the service performs <code>secretsmanager:DeleteSecret</code> on your behalf, but only when the provider's credential is held in a secret the service created. A provider that references a secret you own leaves that secret untouched.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
            credential_provider_identifier (str): <p>Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.delete_credential_provider_request.DeleteCredentialProviderRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.delete_credential_provider_response.DeleteCredentialProviderResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.delete_credential_provider

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.delete_credential_provider.async_delete_credential_provider(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCredentialProvider")
        )
        input_: capo_credentialbroker_control.types.delete_credential_provider_request.DeleteCredentialProviderRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier,
            "credential_provider_identifier": credential_provider_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_credential_providers(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        name_contains: Optional[
            "capo_credentialbroker_control.types.name_filter.NameFilter"
        ] = None,
        provider_types: Optional[
            "capo_credentialbroker_control.types.provider_type_filter.ProviderTypeFilter"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_credentialbroker_control.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_credentialbroker_control.types.list_credential_providers_response.ListCredentialProvidersResponse":
        """<p>Lists the CredentialProviders in a pool, optionally filtered by name substring and provider type. Each entry is a summary that omits the provider's type-specific configuration; call <code>GetCredentialProvider</code> for a single provider's full detail.</p> <p>Results are returned in no particular order, and the order may change between calls. Do not rely on it.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Parent pool identifier. Accepts an ARN or service-generated ID.</p>
            name_contains (str, optional): <p>Return only providers whose name contains this substring. Matching is case-sensitive. Omit to return providers of any name.</p>
            provider_types (list[capo_credentialbroker_control.types.provider_type.ProviderType], optional): <p>Provider types to include. When omitted, all provider types are returned.</p>
            max_results (int, optional): <p>The maximum number of providers to return in one page. The service might return fewer than the number you request even when more results are available, so check <code>nextToken</code> on every response rather than inferring from the number of items returned.</p>
            next_token (str, optional): <p>Continues a previous <code>ListCredentialProviders</code> call. Set it to the <code>nextToken</code> the previous response returned, passed back unchanged. Valid only when you received a <code>nextToken</code>; there is no dedicated error for a token that is invalid or no longer current, so one is rejected as <code>ValidationException</code>.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.list_credential_providers_request.ListCredentialProvidersRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.list_credential_providers_response.ListCredentialProvidersResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.list_credential_providers

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.list_credential_providers.async_list_credential_providers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCredentialProviders")
        )
        input_: capo_credentialbroker_control.types.list_credential_providers_request.ListCredentialProvidersRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }
        if name_contains is not None:
            input_["name_contains"] = name_contains
        if provider_types is not None:
            input_["provider_types"] = provider_types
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

    async def iter_list_credential_providers(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        name_contains: Optional[
            "capo_credentialbroker_control.types.name_filter.NameFilter"
        ] = None,
        provider_types: Optional[
            "capo_credentialbroker_control.types.provider_type_filter.ProviderTypeFilter"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_credentialbroker_control.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_credentialbroker_control.types.credential_provider_summary.CredentialProviderSummary]":
        _token = next_token
        while True:
            _response = await self.list_credential_providers(
                config_overrides=config_overrides,
                credential_provider_pool_identifier=credential_provider_pool_identifier,
                name_contains=name_contains,
                provider_types=provider_types,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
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
