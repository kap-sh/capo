"""Generated from Smithy shape ``com.amazonaws.schemas#schemas``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_schemas._auth._signers
import capo_schemas._auth._sigv4
from capo_schemas._async import anysleep
from capo_schemas._auth._identity import Credentials
from capo_schemas._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_schemas._auth._zapros_handler import AuthMiddleware
from capo_schemas._pagination import resolve_path as _resolve_path
from capo_schemas._services._aws_config import aaws_config
from capo_schemas._services._pipeline import (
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
from capo_schemas._waiters import path_matches
from capo_schemas.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_schemas.types.__boolean
    import capo_schemas.types.__integer
    import capo_schemas.types.__list_of__string
    import capo_schemas.types.__list_of_get_discovered_schema_version_item_input
    import capo_schemas.types.__string
    import capo_schemas.types.__string_min0_max36
    import capo_schemas.types.__string_min0_max256
    import capo_schemas.types.__string_min1_max100000
    import capo_schemas.types.__string_min20_max1600
    import capo_schemas.types.create_discoverer_request
    import capo_schemas.types.create_discoverer_response
    import capo_schemas.types.create_registry_request
    import capo_schemas.types.create_registry_response
    import capo_schemas.types.create_schema_request
    import capo_schemas.types.create_schema_response
    import capo_schemas.types.delete_discoverer_request
    import capo_schemas.types.delete_registry_request
    import capo_schemas.types.delete_resource_policy_request
    import capo_schemas.types.delete_schema_request
    import capo_schemas.types.delete_schema_version_request
    import capo_schemas.types.describe_code_binding_request
    import capo_schemas.types.describe_code_binding_response
    import capo_schemas.types.describe_discoverer_request
    import capo_schemas.types.describe_discoverer_response
    import capo_schemas.types.describe_registry_request
    import capo_schemas.types.describe_registry_response
    import capo_schemas.types.describe_schema_request
    import capo_schemas.types.describe_schema_response
    import capo_schemas.types.discoverer_summary
    import capo_schemas.types.export_schema_request
    import capo_schemas.types.export_schema_response
    import capo_schemas.types.get_code_binding_source_request
    import capo_schemas.types.get_code_binding_source_response
    import capo_schemas.types.get_discovered_schema_request
    import capo_schemas.types.get_discovered_schema_response
    import capo_schemas.types.get_resource_policy_request
    import capo_schemas.types.get_resource_policy_response
    import capo_schemas.types.list_discoverers_request
    import capo_schemas.types.list_discoverers_response
    import capo_schemas.types.list_registries_request
    import capo_schemas.types.list_registries_response
    import capo_schemas.types.list_schema_versions_request
    import capo_schemas.types.list_schema_versions_response
    import capo_schemas.types.list_schemas_request
    import capo_schemas.types.list_schemas_response
    import capo_schemas.types.list_tags_for_resource_request
    import capo_schemas.types.list_tags_for_resource_response
    import capo_schemas.types.put_code_binding_request
    import capo_schemas.types.put_code_binding_response
    import capo_schemas.types.put_resource_policy_request
    import capo_schemas.types.put_resource_policy_response
    import capo_schemas.types.registry_summary
    import capo_schemas.types.schema_summary
    import capo_schemas.types.schema_version_summary
    import capo_schemas.types.search_schema_summary
    import capo_schemas.types.search_schemas_request
    import capo_schemas.types.search_schemas_response
    import capo_schemas.types.start_discoverer_request
    import capo_schemas.types.start_discoverer_response
    import capo_schemas.types.stop_discoverer_request
    import capo_schemas.types.stop_discoverer_response
    import capo_schemas.types.synthesized_json__string
    import capo_schemas.types.tag_resource_request
    import capo_schemas.types.tags
    import capo_schemas.types.type
    import capo_schemas.types.untag_resource_request
    import capo_schemas.types.update_discoverer_request
    import capo_schemas.types.update_discoverer_response
    import capo_schemas.types.update_registry_request
    import capo_schemas.types.update_registry_response
    import capo_schemas.types.update_schema_request
    import capo_schemas.types.update_schema_response


class AsyncschemasClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncschemasClient:
    """A client for the ``schemas`` service.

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
        self._config = AsyncschemasClientConfig(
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
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncschemasClientConfig = config_overrides or {}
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

    async def create_discoverer(
        self,
        *,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        description: Optional[
            "capo_schemas.types.__string_min0_max256.__stringMin0Max256"
        ] = None,
        source_arn: Optional[
            "capo_schemas.types.__string_min20_max1600.__stringMin20Max1600"
        ] = None,
        cross_account: Optional["capo_schemas.types.__boolean.__boolean"] = None,
        tags: Optional["capo_schemas.types.tags.Tags"] = None,
    ) -> "capo_schemas.types.create_discoverer_response.CreateDiscovererResponse":
        """<p>Creates a discoverer.</p>

        Args:
            description (str, optional): <p>A description for the discoverer.</p>
            source_arn (str, optional): <p>The ARN of the event bus.</p>
            cross_account (bool, optional): <p>Support discovery of schemas in events sent to the bus from another account. (default: true).</p>
            tags (dict[str, str], optional): <p>Tags associated with the resource.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.conflict_exception.ConflictException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.create_discoverer_request.CreateDiscovererRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.create_discoverer_response.CreateDiscovererResponse"
        ]:
            import capo_schemas._operations.schemas.create_discoverer

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.create_discoverer.async_create_discoverer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDiscoverer")
        )
        input_: capo_schemas.types.create_discoverer_request.CreateDiscovererRequest = {}
        if description is not None:
            input_["description"] = description
        if source_arn is not None:
            input_["source_arn"] = source_arn
        if cross_account is not None:
            input_["cross_account"] = cross_account
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_registry(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        description: Optional[
            "capo_schemas.types.__string_min0_max256.__stringMin0Max256"
        ] = None,
        tags: Optional["capo_schemas.types.tags.Tags"] = None,
    ) -> "capo_schemas.types.create_registry_response.CreateRegistryResponse":
        """<p>Creates a registry.</p>

        Args:
            description (str, optional): <p>A description of the registry to be created.</p>
            registry_name (str): <p>The name of the registry.</p>
            tags (dict[str, str], optional): <p>Tags to associate with the registry.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.conflict_exception.ConflictException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.create_registry_request.CreateRegistryRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.create_registry_response.CreateRegistryResponse"
        ]:
            import capo_schemas._operations.schemas.create_registry

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.create_registry.async_create_registry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateRegistry")
        )
        input_: capo_schemas.types.create_registry_request.CreateRegistryRequest = {
            "registry_name": registry_name
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_schema(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        content: Optional[
            "capo_schemas.types.__string_min1_max100000.__stringMin1Max100000"
        ] = None,
        description: Optional[
            "capo_schemas.types.__string_min0_max256.__stringMin0Max256"
        ] = None,
        tags: Optional["capo_schemas.types.tags.Tags"] = None,
        type: Optional["capo_schemas.types.type.Type"] = None,
    ) -> "capo_schemas.types.create_schema_response.CreateSchemaResponse":
        """<p>Creates a schema definition.</p> <note><p>Inactive schemas will be deleted after two years.</p></note>

        Args:
            content (str, optional): <p>The source of the schema definition.</p>
            description (str, optional): <p>A description of the schema.</p>
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>
            tags (dict[str, str], optional): <p>Tags associated with the schema.</p>
            type (capo_schemas.types.type.Type, optional): <p>The type of schema.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.create_schema_request.CreateSchemaRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.create_schema_response.CreateSchemaResponse"
        ]:
            import capo_schemas._operations.schemas.create_schema

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.create_schema.async_create_schema(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSchema")
        )
        input_: capo_schemas.types.create_schema_request.CreateSchemaRequest = {
            "registry_name": registry_name,
            "schema_name": schema_name,
        }
        if content is not None:
            input_["content"] = content
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
        if type is not None:
            input_["type"] = type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_discoverer(
        self,
        *,
        discoverer_id: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
    ) -> None:
        """<p>Deletes a discoverer.</p>

        Args:
            discoverer_id (str): <p>The ID of the discoverer.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.delete_discoverer_request.DeleteDiscovererRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_schemas._operations.schemas.delete_discoverer

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.delete_discoverer.async_delete_discoverer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDiscoverer")
        )
        input_: capo_schemas.types.delete_discoverer_request.DeleteDiscovererRequest = {
            "discoverer_id": discoverer_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_registry(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
    ) -> None:
        """<p>Deletes a Registry.</p>

        Args:
            registry_name (str): <p>The name of the registry.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.delete_registry_request.DeleteRegistryRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_schemas._operations.schemas.delete_registry

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.delete_registry.async_delete_registry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRegistry")
        )
        input_: capo_schemas.types.delete_registry_request.DeleteRegistryRequest = {
            "registry_name": registry_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_resource_policy(
        self,
        *,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        registry_name: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> None:
        """<p>Delete the resource-based policy attached to the specified registry.</p>

        Args:
            registry_name (str, optional): <p>The name of the registry.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.delete_resource_policy_request.DeleteResourcePolicyRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_schemas._operations.schemas.delete_resource_policy

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.delete_resource_policy.async_delete_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResourcePolicy")
        )
        input_: capo_schemas.types.delete_resource_policy_request.DeleteResourcePolicyRequest = {}
        if registry_name is not None:
            input_["registry_name"] = registry_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_schema(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
    ) -> None:
        """<p>Delete a schema definition.</p>

        Args:
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.delete_schema_request.DeleteSchemaRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_schemas._operations.schemas.delete_schema

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.delete_schema.async_delete_schema(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSchema")
        )
        input_: capo_schemas.types.delete_schema_request.DeleteSchemaRequest = {
            "registry_name": registry_name,
            "schema_name": schema_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_schema_version(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        schema_version: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
    ) -> None:
        """<p>Delete the schema version definition</p>

        Args:
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>
            schema_version (str): The version number of the schema

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.delete_schema_version_request.DeleteSchemaVersionRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_schemas._operations.schemas.delete_schema_version

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.delete_schema_version.async_delete_schema_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSchemaVersion")
        )
        input_: capo_schemas.types.delete_schema_version_request.DeleteSchemaVersionRequest = {
            "registry_name": registry_name,
            "schema_name": schema_name,
            "schema_version": schema_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_code_binding(
        self,
        *,
        language: "capo_schemas.types.__string.__string",
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        schema_version: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> (
        "capo_schemas.types.describe_code_binding_response.DescribeCodeBindingResponse"
    ):
        """<p>Describe the code binding URI.</p>

        Args:
            language (str): <p>The language of the code binding.</p>
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>
            schema_version (str, optional): <p>Specifying this limits the results to only this schema version.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.too_many_requests_exception.TooManyRequestsException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.describe_code_binding_request.DescribeCodeBindingRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.describe_code_binding_response.DescribeCodeBindingResponse"
        ]:
            import capo_schemas._operations.schemas.describe_code_binding

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.describe_code_binding.async_describe_code_binding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeCodeBinding")
        )
        input_: capo_schemas.types.describe_code_binding_request.DescribeCodeBindingRequest = {
            "language": language,
            "registry_name": registry_name,
            "schema_name": schema_name,
        }
        if schema_version is not None:
            input_["schema_version"] = schema_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_code_binding_exists(
        self,
        *,
        language: "capo_schemas.types.__string.__string",
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        max_wait_time: float,
        min_delay: float = 2,
        max_delay: float = 120,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        schema_version: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> (
        "capo_schemas.types.describe_code_binding_response.DescribeCodeBindingResponse"
    ):
        """Wait until code binding is generated

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            language (str): <p>The language of the code binding.</p>
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>
            schema_version (str, optional): <p>Specifying this limits the results to only this schema version.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_schemas.types.describe_code_binding_response.DescribeCodeBindingResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_code_binding(  # noqa: F841
                    config_overrides=config_overrides,
                    language=language,
                    registry_name=registry_name,
                    schema_name=schema_name,
                    schema_version=schema_version,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_COMPLETE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output),
                "stringEquals",
                "CREATE_IN_PROGRESS",
            ):
                pass
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "CREATE_FAILED"
            ):
                raise WaiterFailedError(
                    "code_binding_exists",
                    "output Status stringEquals CREATE_FAILED (state=failure)",
                )
            elif op_error is not None and op_error.code == "NotFoundException":
                raise WaiterFailedError(
                    "code_binding_exists", "errorType=NotFoundException (state=failure)"
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("code_binding_exists", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def describe_discoverer(
        self,
        *,
        discoverer_id: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
    ) -> "capo_schemas.types.describe_discoverer_response.DescribeDiscovererResponse":
        """<p>Describes the discoverer.</p>

        Args:
            discoverer_id (str): <p>The ID of the discoverer.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.describe_discoverer_request.DescribeDiscovererRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.describe_discoverer_response.DescribeDiscovererResponse"
        ]:
            import capo_schemas._operations.schemas.describe_discoverer

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.describe_discoverer.async_describe_discoverer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeDiscoverer")
        )
        input_: capo_schemas.types.describe_discoverer_request.DescribeDiscovererRequest = {
            "discoverer_id": discoverer_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_registry(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
    ) -> "capo_schemas.types.describe_registry_response.DescribeRegistryResponse":
        """<p>Describes the registry.</p>

        Args:
            registry_name (str): <p>The name of the registry.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.describe_registry_request.DescribeRegistryRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.describe_registry_response.DescribeRegistryResponse"
        ]:
            import capo_schemas._operations.schemas.describe_registry

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.describe_registry.async_describe_registry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeRegistry")
        )
        input_: capo_schemas.types.describe_registry_request.DescribeRegistryRequest = {
            "registry_name": registry_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_schema(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        schema_version: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.describe_schema_response.DescribeSchemaResponse":
        """<p>Retrieve the schema definition.</p>

        Args:
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>
            schema_version (str, optional): <p>Specifying this limits the results to only this schema version.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.describe_schema_request.DescribeSchemaRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.describe_schema_response.DescribeSchemaResponse"
        ]:
            import capo_schemas._operations.schemas.describe_schema

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.describe_schema.async_describe_schema(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSchema")
        )
        input_: capo_schemas.types.describe_schema_request.DescribeSchemaRequest = {
            "registry_name": registry_name,
            "schema_name": schema_name,
        }
        if schema_version is not None:
            input_["schema_version"] = schema_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def export_schema(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        schema_version: Optional["capo_schemas.types.__string.__string"] = None,
        type: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.export_schema_response.ExportSchemaResponse":
        """export_schema

        Args:
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>
            schema_version (str, optional): <p>Specifying this limits the results to only this schema version.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.too_many_requests_exception.TooManyRequestsException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.export_schema_request.ExportSchemaRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.export_schema_response.ExportSchemaResponse"
        ]:
            import capo_schemas._operations.schemas.export_schema

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.export_schema.async_export_schema(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ExportSchema")
        )
        input_: capo_schemas.types.export_schema_request.ExportSchemaRequest = {
            "registry_name": registry_name,
            "schema_name": schema_name,
        }
        if schema_version is not None:
            input_["schema_version"] = schema_version
        if type is not None:
            input_["type"] = type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_code_binding_source(
        self,
        *,
        language: "capo_schemas.types.__string.__string",
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        schema_version: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.get_code_binding_source_response.GetCodeBindingSourceResponse":
        """<p>Get the code binding source URI.</p>

        Args:
            language (str): <p>The language of the code binding.</p>
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>
            schema_version (str, optional): <p>Specifying this limits the results to only this schema version.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.too_many_requests_exception.TooManyRequestsException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.get_code_binding_source_request.GetCodeBindingSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.get_code_binding_source_response.GetCodeBindingSourceResponse"
        ]:
            import capo_schemas._operations.schemas.get_code_binding_source

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.get_code_binding_source.async_get_code_binding_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCodeBindingSource")
        )
        input_: capo_schemas.types.get_code_binding_source_request.GetCodeBindingSourceRequest = {
            "language": language,
            "registry_name": registry_name,
            "schema_name": schema_name,
        }
        if schema_version is not None:
            input_["schema_version"] = schema_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_discovered_schema(
        self,
        *,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        events: Optional[
            "capo_schemas.types.__list_of_get_discovered_schema_version_item_input.__listOfGetDiscoveredSchemaVersionItemInput"
        ] = None,
        type: Optional["capo_schemas.types.type.Type"] = None,
    ) -> (
        "capo_schemas.types.get_discovered_schema_response.GetDiscoveredSchemaResponse"
    ):
        """<p>Get the discovered schema that was generated based on sampled events.</p>

        Args:
            events (list[str], optional): <p>An array of strings where each string is a JSON event. These are the events that were used to generate the schema. The array includes a single type of event and has a maximum size of 10 events.</p>
            type (capo_schemas.types.type.Type, optional): <p>The type of event.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.get_discovered_schema_request.GetDiscoveredSchemaRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.get_discovered_schema_response.GetDiscoveredSchemaResponse"
        ]:
            import capo_schemas._operations.schemas.get_discovered_schema

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.get_discovered_schema.async_get_discovered_schema(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDiscoveredSchema")
        )
        input_: capo_schemas.types.get_discovered_schema_request.GetDiscoveredSchemaRequest = {}
        if events is not None:
            input_["events"] = events
        if type is not None:
            input_["type"] = type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resource_policy(
        self,
        *,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        registry_name: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.get_resource_policy_response.GetResourcePolicyResponse":
        """<p>Retrieves the resource-based policy attached to a given registry.</p>

        Args:
            registry_name (str, optional): <p>The name of the registry.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.get_resource_policy_request.GetResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.get_resource_policy_response.GetResourcePolicyResponse"
        ]:
            import capo_schemas._operations.schemas.get_resource_policy

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.get_resource_policy.async_get_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourcePolicy")
        )
        input_: capo_schemas.types.get_resource_policy_request.GetResourcePolicyRequest = {}
        if registry_name is not None:
            input_["registry_name"] = registry_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_discoverers(
        self,
        *,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        discoverer_id_prefix: Optional["capo_schemas.types.__string.__string"] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
        source_arn_prefix: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.list_discoverers_response.ListDiscoverersResponse":
        """<p>List the discoverers.</p>

        Args:
            discoverer_id_prefix (str, optional): <p>Specifying this limits the results to only those discoverer IDs that start with the specified prefix.</p>
            next_token (str, optional): <p>The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts.</p>
            source_arn_prefix (str, optional): <p>Specifying this limits the results to only those ARNs that start with the specified prefix.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.list_discoverers_request.ListDiscoverersRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.list_discoverers_response.ListDiscoverersResponse"
        ]:
            import capo_schemas._operations.schemas.list_discoverers

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.list_discoverers.async_list_discoverers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDiscoverers")
        )
        input_: capo_schemas.types.list_discoverers_request.ListDiscoverersRequest = {}
        if discoverer_id_prefix is not None:
            input_["discoverer_id_prefix"] = discoverer_id_prefix
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token
        if source_arn_prefix is not None:
            input_["source_arn_prefix"] = source_arn_prefix

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_discoverers(
        self,
        *,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        discoverer_id_prefix: Optional["capo_schemas.types.__string.__string"] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
        source_arn_prefix: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_schemas.types.discoverer_summary.DiscovererSummary]":
        _token = next_token
        while True:
            _response = await self.list_discoverers(
                config_overrides=config_overrides,
                discoverer_id_prefix=discoverer_id_prefix,
                limit=limit,
                next_token=_token,
                source_arn_prefix=source_arn_prefix,
            )
            _page = _resolve_path(_response, ("discoverers",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_registries(
        self,
        *,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
        registry_name_prefix: Optional["capo_schemas.types.__string.__string"] = None,
        scope: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.list_registries_response.ListRegistriesResponse":
        """<p>List the registries.</p>

        Args:
            next_token (str, optional): <p>The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts.</p>
            registry_name_prefix (str, optional): <p>Specifying this limits the results to only those registry names that start with the specified prefix.</p>
            scope (str, optional): <p>Can be set to Local or AWS to limit responses to your custom registries, or the ones provided by AWS.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.list_registries_request.ListRegistriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.list_registries_response.ListRegistriesResponse"
        ]:
            import capo_schemas._operations.schemas.list_registries

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.list_registries.async_list_registries(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRegistries")
        )
        input_: capo_schemas.types.list_registries_request.ListRegistriesRequest = {}
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token
        if registry_name_prefix is not None:
            input_["registry_name_prefix"] = registry_name_prefix
        if scope is not None:
            input_["scope"] = scope

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_registries(
        self,
        *,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
        registry_name_prefix: Optional["capo_schemas.types.__string.__string"] = None,
        scope: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_schemas.types.registry_summary.RegistrySummary]":
        _token = next_token
        while True:
            _response = await self.list_registries(
                config_overrides=config_overrides,
                limit=limit,
                next_token=_token,
                registry_name_prefix=registry_name_prefix,
                scope=scope,
            )
            _page = _resolve_path(_response, ("registries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_schemas(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
        schema_name_prefix: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.list_schemas_response.ListSchemasResponse":
        """<p>List the schemas.</p>

        Args:
            next_token (str, optional): <p>The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts.</p>
            registry_name (str): <p>The name of the registry.</p>
            schema_name_prefix (str, optional): <p>Specifying this limits the results to only those schema names that start with the specified prefix.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.list_schemas_request.ListSchemasRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.list_schemas_response.ListSchemasResponse"
        ]:
            import capo_schemas._operations.schemas.list_schemas

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.list_schemas.async_list_schemas(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSchemas")
        )
        input_: capo_schemas.types.list_schemas_request.ListSchemasRequest = {
            "registry_name": registry_name
        }
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token
        if schema_name_prefix is not None:
            input_["schema_name_prefix"] = schema_name_prefix

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_schemas(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
        schema_name_prefix: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_schemas.types.schema_summary.SchemaSummary]":
        _token = next_token
        while True:
            _response = await self.list_schemas(
                config_overrides=config_overrides,
                limit=limit,
                next_token=_token,
                registry_name=registry_name,
                schema_name_prefix=schema_name_prefix,
            )
            _page = _resolve_path(_response, ("schemas",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_schema_versions(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.list_schema_versions_response.ListSchemaVersionsResponse":
        """<p>Provides a list of the schema versions and related information.</p>

        Args:
            next_token (str, optional): <p>The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts.</p>
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.list_schema_versions_request.ListSchemaVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.list_schema_versions_response.ListSchemaVersionsResponse"
        ]:
            import capo_schemas._operations.schemas.list_schema_versions

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.list_schema_versions.async_list_schema_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSchemaVersions")
        )
        input_: capo_schemas.types.list_schema_versions_request.ListSchemaVersionsRequest = {
            "registry_name": registry_name,
            "schema_name": schema_name,
        }
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_schema_versions(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> (
        "AsyncIterator[capo_schemas.types.schema_version_summary.SchemaVersionSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_schema_versions(
                config_overrides=config_overrides,
                limit=limit,
                next_token=_token,
                registry_name=registry_name,
                schema_name=schema_name,
            )
            _page = _resolve_path(_response, ("schema_versions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
    ) -> (
        "capo_schemas.types.list_tags_for_resource_response.ListTagsForResourceResponse"
    ):
        """<p>Get tags for resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_schemas._operations.schemas.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_schemas.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_code_binding(
        self,
        *,
        language: "capo_schemas.types.__string.__string",
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        schema_version: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.put_code_binding_response.PutCodeBindingResponse":
        """<p>Put code binding URI</p>

        Args:
            language (str): <p>The language of the code binding.</p>
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>
            schema_version (str, optional): <p>Specifying this limits the results to only this schema version.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.gone_exception.GoneException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.too_many_requests_exception.TooManyRequestsException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.put_code_binding_request.PutCodeBindingRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.put_code_binding_response.PutCodeBindingResponse"
        ]:
            import capo_schemas._operations.schemas.put_code_binding

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.put_code_binding.async_put_code_binding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutCodeBinding")
        )
        input_: capo_schemas.types.put_code_binding_request.PutCodeBindingRequest = {
            "language": language,
            "registry_name": registry_name,
            "schema_name": schema_name,
        }
        if schema_version is not None:
            input_["schema_version"] = schema_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_resource_policy(
        self,
        *,
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        policy: Optional[
            "capo_schemas.types.synthesized_json__string.SynthesizedJson__string"
        ] = None,
        registry_name: Optional["capo_schemas.types.__string.__string"] = None,
        revision_id: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.put_resource_policy_response.PutResourcePolicyResponse":
        """<p>The name of the policy.</p>

        Args:
            policy (str, optional): <p>The resource-based policy.</p>
            registry_name (str, optional): <p>The name of the registry.</p>
            revision_id (str, optional): <p>The revision ID of the policy.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.precondition_failed_exception.PreconditionFailedException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.put_resource_policy_request.PutResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.put_resource_policy_response.PutResourcePolicyResponse"
        ]:
            import capo_schemas._operations.schemas.put_resource_policy

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.put_resource_policy.async_put_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutResourcePolicy")
        )
        input_: capo_schemas.types.put_resource_policy_request.PutResourcePolicyRequest = {}
        if policy is not None:
            input_["policy"] = policy
        if registry_name is not None:
            input_["registry_name"] = registry_name
        if revision_id is not None:
            input_["revision_id"] = revision_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_schemas(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        keywords: Optional["capo_schemas.types.__string.__string"] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "capo_schemas.types.search_schemas_response.SearchSchemasResponse":
        """<p>Search the schemas</p>

        Args:
            keywords (str, optional): <p>Specifying this limits the results to only schemas that include the provided keywords.</p>
            next_token (str, optional): <p>The token that specifies the next page of results to return. To request the first page, leave NextToken empty. The token will expire in 24 hours, and cannot be shared with other accounts.</p>
            registry_name (str): <p>The name of the registry.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.search_schemas_request.SearchSchemasRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.search_schemas_response.SearchSchemasResponse"
        ]:
            import capo_schemas._operations.schemas.search_schemas

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.search_schemas.async_search_schemas(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchSchemas")
        )
        input_: capo_schemas.types.search_schemas_request.SearchSchemasRequest = {
            "registry_name": registry_name
        }
        if keywords is not None:
            input_["keywords"] = keywords
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_schemas(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        keywords: Optional["capo_schemas.types.__string.__string"] = None,
        limit: Optional["capo_schemas.types.__integer.__integer"] = None,
        next_token: Optional["capo_schemas.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_schemas.types.search_schema_summary.SearchSchemaSummary]":
        _token = next_token
        while True:
            _response = await self.search_schemas(
                config_overrides=config_overrides,
                keywords=keywords,
                limit=limit,
                next_token=_token,
                registry_name=registry_name,
            )
            _page = _resolve_path(_response, ("schemas",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_discoverer(
        self,
        *,
        discoverer_id: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
    ) -> "capo_schemas.types.start_discoverer_response.StartDiscovererResponse":
        """<p>Starts the discoverer</p>

        Args:
            discoverer_id (str): <p>The ID of the discoverer.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.start_discoverer_request.StartDiscovererRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.start_discoverer_response.StartDiscovererResponse"
        ]:
            import capo_schemas._operations.schemas.start_discoverer

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.start_discoverer.async_start_discoverer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartDiscoverer")
        )
        input_: capo_schemas.types.start_discoverer_request.StartDiscovererRequest = {
            "discoverer_id": discoverer_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_discoverer(
        self,
        *,
        discoverer_id: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
    ) -> "capo_schemas.types.stop_discoverer_response.StopDiscovererResponse":
        """<p>Stops the discoverer</p>

        Args:
            discoverer_id (str): <p>The ID of the discoverer.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.stop_discoverer_request.StopDiscovererRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.stop_discoverer_response.StopDiscovererResponse"
        ]:
            import capo_schemas._operations.schemas.stop_discoverer

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.stop_discoverer.async_stop_discoverer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopDiscoverer")
        )
        input_: capo_schemas.types.stop_discoverer_request.StopDiscovererRequest = {
            "discoverer_id": discoverer_id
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
        resource_arn: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        tags: Optional["capo_schemas.types.tags.Tags"] = None,
    ) -> None:
        """<p>Add tags to a resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource.</p>
            tags (dict[str, str], optional): <p>Tags associated with the resource.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_schemas._operations.schemas.tag_resource

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_schemas.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn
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

    async def untag_resource(
        self,
        *,
        resource_arn: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        tag_keys: Optional[
            "capo_schemas.types.__list_of__string.__listOf__string"
        ] = None,
    ) -> None:
        """<p>Removes tags from a resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource.</p>
            tag_keys (list[str], optional): <p>Keys of key-value pairs.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_schemas._operations.schemas.untag_resource

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_schemas.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn
        }
        if tag_keys is not None:
            input_["tag_keys"] = tag_keys

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_discoverer(
        self,
        *,
        discoverer_id: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        description: Optional[
            "capo_schemas.types.__string_min0_max256.__stringMin0Max256"
        ] = None,
        cross_account: Optional["capo_schemas.types.__boolean.__boolean"] = None,
    ) -> "capo_schemas.types.update_discoverer_response.UpdateDiscovererResponse":
        """<p>Updates the discoverer</p>

        Args:
            description (str, optional): <p>The description of the discoverer to update.</p>
            discoverer_id (str): <p>The ID of the discoverer.</p>
            cross_account (bool, optional): <p>Support discovery of schemas in events sent to the bus from another account. (default: true)</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.update_discoverer_request.UpdateDiscovererRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.update_discoverer_response.UpdateDiscovererResponse"
        ]:
            import capo_schemas._operations.schemas.update_discoverer

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.update_discoverer.async_update_discoverer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDiscoverer")
        )
        input_: capo_schemas.types.update_discoverer_request.UpdateDiscovererRequest = {
            "discoverer_id": discoverer_id
        }
        if description is not None:
            input_["description"] = description
        if cross_account is not None:
            input_["cross_account"] = cross_account

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_registry(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        description: Optional[
            "capo_schemas.types.__string_min0_max256.__stringMin0Max256"
        ] = None,
    ) -> "capo_schemas.types.update_registry_response.UpdateRegistryResponse":
        """<p>Updates a registry.</p>

        Args:
            description (str, optional): <p>The description of the registry to update.</p>
            registry_name (str): <p>The name of the registry.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.unauthorized_exception.UnauthorizedException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.update_registry_request.UpdateRegistryRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.update_registry_response.UpdateRegistryResponse"
        ]:
            import capo_schemas._operations.schemas.update_registry

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.update_registry.async_update_registry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateRegistry")
        )
        input_: capo_schemas.types.update_registry_request.UpdateRegistryRequest = {
            "registry_name": registry_name
        }
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_schema(
        self,
        *,
        registry_name: "capo_schemas.types.__string.__string",
        schema_name: "capo_schemas.types.__string.__string",
        config_overrides: Optional[AsyncschemasClientConfig] = None,
        client_token_id: Optional[
            "capo_schemas.types.__string_min0_max36.__stringMin0Max36"
        ] = None,
        content: Optional[
            "capo_schemas.types.__string_min1_max100000.__stringMin1Max100000"
        ] = None,
        description: Optional[
            "capo_schemas.types.__string_min0_max256.__stringMin0Max256"
        ] = None,
        type: Optional["capo_schemas.types.type.Type"] = None,
    ) -> "capo_schemas.types.update_schema_response.UpdateSchemaResponse":
        """<p>Updates the schema definition</p> <note><p>Inactive schemas will be deleted after two years.</p></note>

        Args:
            client_token_id (str, optional): <p>The ID of the client token.</p>
            content (str, optional): <p>The source of the schema definition.</p>
            description (str, optional): <p>The description of the schema.</p>
            registry_name (str): <p>The name of the registry.</p>
            schema_name (str): <p>The name of the schema.</p>
            type (capo_schemas.types.type.Type, optional): <p>The schema type for the events schema.</p>

        Raises:
            capo_schemas.errors.bad_request_exception.BadRequestException
            capo_schemas.errors.forbidden_exception.ForbiddenException
            capo_schemas.errors.internal_server_error_exception.InternalServerErrorException
            capo_schemas.errors.not_found_exception.NotFoundException
            capo_schemas.errors.service_unavailable_exception.ServiceUnavailableException
            capo_schemas.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_schemas.types.update_schema_request.UpdateSchemaRequest]",
        ) -> AsyncOperationResponse[
            "capo_schemas.types.update_schema_response.UpdateSchemaResponse"
        ]:
            import capo_schemas._operations.schemas.update_schema

            (
                output,
                http_response,
            ) = await capo_schemas._operations.schemas.update_schema.async_update_schema(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateSchema")
        )
        input_: capo_schemas.types.update_schema_request.UpdateSchemaRequest = {
            "registry_name": registry_name,
            "schema_name": schema_name,
        }
        if client_token_id is None:
            client_token_id = str(uuid.uuid4())
        input_["client_token_id"] = client_token_id
        if content is not None:
            input_["content"] = content
        if description is not None:
            input_["description"] = description
        if type is not None:
            input_["type"] = type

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
