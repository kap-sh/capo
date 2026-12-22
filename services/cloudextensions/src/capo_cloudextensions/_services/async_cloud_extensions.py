"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ControlPlane``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_cloudextensions._auth._signers
import capo_cloudextensions._auth._sigv4
from capo_cloudextensions._auth._identity import Credentials
from capo_cloudextensions._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_cloudextensions._auth._zapros_handler import AuthMiddleware
from capo_cloudextensions._pagination import resolve_path as _resolve_path
from capo_cloudextensions._resources.control_plane.extension import AsyncExtension
from capo_cloudextensions._resources.control_plane.profile import AsyncProfile
from capo_cloudextensions._services._aws_config import aaws_config
from capo_cloudextensions._services._pipeline import (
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
    import capo_cloudextensions.types.arn
    import capo_cloudextensions.types.capability_path_list
    import capo_cloudextensions.types.clearable_description_256
    import capo_cloudextensions.types.clearable_role_arn
    import capo_cloudextensions.types.client_token
    import capo_cloudextensions.types.create_profile_entry_input
    import capo_cloudextensions.types.create_profile_entry_output
    import capo_cloudextensions.types.create_profile_input
    import capo_cloudextensions.types.create_profile_output
    import capo_cloudextensions.types.delete_profile_entry_input
    import capo_cloudextensions.types.delete_profile_input
    import capo_cloudextensions.types.description_256
    import capo_cloudextensions.types.extension_defaults
    import capo_cloudextensions.types.extension_id
    import capo_cloudextensions.types.extension_summary
    import capo_cloudextensions.types.get_extension_input
    import capo_cloudextensions.types.get_extension_output
    import capo_cloudextensions.types.get_profile_entry_input
    import capo_cloudextensions.types.get_profile_entry_output
    import capo_cloudextensions.types.get_profile_input
    import capo_cloudextensions.types.get_profile_output
    import capo_cloudextensions.types.identifier
    import capo_cloudextensions.types.interface_options_map
    import capo_cloudextensions.types.list_extension_versions_input
    import capo_cloudextensions.types.list_extension_versions_output
    import capo_cloudextensions.types.list_extensions_input
    import capo_cloudextensions.types.list_extensions_output
    import capo_cloudextensions.types.list_profile_entries_input
    import capo_cloudextensions.types.list_profile_entries_output
    import capo_cloudextensions.types.list_profiles_input
    import capo_cloudextensions.types.list_profiles_output
    import capo_cloudextensions.types.list_tags_for_resource_input
    import capo_cloudextensions.types.list_tags_for_resource_output
    import capo_cloudextensions.types.max_results
    import capo_cloudextensions.types.name
    import capo_cloudextensions.types.next_token
    import capo_cloudextensions.types.profile_entry_summary
    import capo_cloudextensions.types.profile_summary
    import capo_cloudextensions.types.role_arn
    import capo_cloudextensions.types.semantic_version
    import capo_cloudextensions.types.semantic_version_selector
    import capo_cloudextensions.types.settings
    import capo_cloudextensions.types.string_1_32
    import capo_cloudextensions.types.tag_key_list
    import capo_cloudextensions.types.tag_map
    import capo_cloudextensions.types.tag_resource_input
    import capo_cloudextensions.types.tag_resource_output
    import capo_cloudextensions.types.untag_resource_input
    import capo_cloudextensions.types.untag_resource_output
    import capo_cloudextensions.types.update_profile_entry_input
    import capo_cloudextensions.types.update_profile_entry_output
    import capo_cloudextensions.types.update_profile_input
    import capo_cloudextensions.types.update_profile_output
    import capo_cloudextensions.types.version_policy


class AsyncCloudExtensionsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncCloudExtensionsClient:
    """A client for the ``CloudExtensions`` service.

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
        self._config = AsyncCloudExtensionsClientConfig(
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
        self.extension = AsyncExtension(self)
        self.profile = AsyncProfile(self)

    def operation_options(
        self,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncCloudExtensionsClientConfig = config_overrides or {}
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
        resource_arn: "capo_cloudextensions.types.arn.Arn",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
    ) -> "capo_cloudextensions.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """Lists the tags on a profile or profile entry.

        Args:
            resource_arn (str): The ARN of the profile or profile entry whose tags to list.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_cloudextensions.types.list_tags_for_resource_input.ListTagsForResourceInput = {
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
        resource_arn: "capo_cloudextensions.types.arn.Arn",
        tags: "capo_cloudextensions.types.tag_map.TagMap",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
    ) -> "capo_cloudextensions.types.tag_resource_output.TagResourceOutput":
        """Adds tags to a profile or profile entry. A tag whose key the resource already has replaces that tag's value.

        Args:
            resource_arn (str): The ARN of the profile or profile entry to tag.
            tags (dict[str, str]): The tags to add or replace.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.tag_resource

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_cloudextensions.types.tag_resource_input.TagResourceInput = {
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
        resource_arn: "capo_cloudextensions.types.arn.Arn",
        tag_keys: "capo_cloudextensions.types.tag_key_list.TagKeyList",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
    ) -> "capo_cloudextensions.types.untag_resource_output.UntagResourceOutput":
        """Removes tags from a profile or profile entry.

        Args:
            resource_arn (str): The ARN of the profile or profile entry to remove tags from.
            tag_keys (list[str]): The keys of the tags to remove.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.untag_resource

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_cloudextensions.types.untag_resource_input.UntagResourceInput = {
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

    async def get_extension(
        self,
        identifier: "capo_cloudextensions.types.extension_id.ExtensionId",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        extension_version: Optional[
            "capo_cloudextensions.types.semantic_version.SemanticVersion"
        ] = None,
    ) -> "capo_cloudextensions.types.get_extension_output.GetExtensionOutput":
        """Retrieves a released extension by its id. By default returns the latest version; use the version parameter to retrieve a specific release.

        Args:
            identifier (str): The id of the extension, such as aws:secretsmanager.
            extension_version (str, optional): The version to retrieve. Omit it to retrieve the latest release.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.get_extension_input.GetExtensionInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.get_extension_output.GetExtensionOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.get_extension

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.get_extension.async_get_extension(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("GetExtension")
        )
        input_: capo_cloudextensions.types.get_extension_input.GetExtensionInput = {
            "identifier": identifier
        }
        if extension_version is not None:
            input_["extension_version"] = extension_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_extensions(
        self,
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_extensions_output.ListExtensionsOutput":
        """Lists released extensions. Returns the latest version of each extension.

        Args:
            max_results (int, optional): The maximum number of extensions to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.list_extensions_input.ListExtensionsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.list_extensions_output.ListExtensionsOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_extensions

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.list_extensions.async_list_extensions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("ListExtensions")
        )
        input_: capo_cloudextensions.types.list_extensions_input.ListExtensionsInput = {}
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

    async def iter_list_extensions(
        self,
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_cloudextensions.types.extension_summary.ExtensionSummary]":
        _token = next_token
        while True:
            _response = await self.list_extensions(
                config_overrides=config_overrides,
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

    async def list_extension_versions(
        self,
        identifier: "capo_cloudextensions.types.extension_id.ExtensionId",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        version_selector: Optional[
            "capo_cloudextensions.types.semantic_version_selector.SemanticVersionSelector"
        ] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_extension_versions_output.ListExtensionVersionsOutput":
        """Lists the released versions of an extension, newest first, optionally filtered by a version selector.

        Args:
            identifier (str): The id of the extension whose versions to list.
            version_selector (str, optional): Optional selector that limits the results to matching versions, such as `1.x.x`.
            max_results (int, optional): The maximum number of versions to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.list_extension_versions_input.ListExtensionVersionsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.list_extension_versions_output.ListExtensionVersionsOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_extension_versions

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.list_extension_versions.async_list_extension_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("ListExtensionVersions")
        )
        input_: capo_cloudextensions.types.list_extension_versions_input.ListExtensionVersionsInput = {
            "identifier": identifier
        }
        if version_selector is not None:
            input_["version_selector"] = version_selector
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

    async def iter_list_extension_versions(
        self,
        identifier: "capo_cloudextensions.types.extension_id.ExtensionId",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        version_selector: Optional[
            "capo_cloudextensions.types.semantic_version_selector.SemanticVersionSelector"
        ] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_cloudextensions.types.extension_summary.ExtensionSummary]":
        _token = next_token
        while True:
            _response = await self.list_extension_versions(
                identifier=identifier,
                config_overrides=config_overrides,
                version_selector=version_selector,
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

    async def create_profile(
        self,
        name: "capo_cloudextensions.types.name.Name",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        client_token: Optional[
            "capo_cloudextensions.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_cloudextensions.types.description_256.Description_256"
        ] = None,
        extension_defaults: Optional[
            "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
        ] = None,
        tags: Optional["capo_cloudextensions.types.tag_map.TagMap"] = None,
    ) -> "capo_cloudextensions.types.create_profile_output.CreateProfileOutput":
        """Creates a new profile. The profile name must be unique within the account.

        Args:
            name (str): The name of the profile. Must be unique within the account.
            description (str, optional): A human-readable description of the profile's purpose or target environment.
            extension_defaults (capo_cloudextensions.types.extension_defaults.ExtensionDefaults, optional): Default values used by the extensions in this profile. These can be overridden at the profile entry level.
            tags (dict[str, str], optional): Tags to assign to the profile.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would exceed a service quota for the account.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.create_profile_input.CreateProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.create_profile_output.CreateProfileOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.create_profile

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.create_profile.async_create_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudextensions.types.create_profile_input.CreateProfileInput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.create_profile_input

            return capo_cloudextensions.types.create_profile_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudextensions.types.create_profile_output.CreateProfileOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.create_profile_output

            return capo_cloudextensions.types.create_profile_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "CreateProfile",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudextensions.types.create_profile_input.CreateProfileInput = {
            "name": name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if extension_defaults is not None:
            input_["extension_defaults"] = extension_defaults
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_profile(
        self,
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
    ) -> "capo_cloudextensions.types.get_profile_output.GetProfileOutput":
        """Retrieves a profile by its identifier (id or name).

        Args:
            identifier (str): The identifier (id or name) of the profile.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.get_profile_input.GetProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.get_profile_output.GetProfileOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.get_profile

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.get_profile.async_get_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudextensions.types.get_profile_output.GetProfileOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.get_profile_output

            return capo_cloudextensions.types.get_profile_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("GetProfile", redact_output=_redact_output),
        )
        input_: capo_cloudextensions.types.get_profile_input.GetProfileInput = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_profile(
        self,
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        name: Optional["capo_cloudextensions.types.name.Name"] = None,
        description: Optional[
            "capo_cloudextensions.types.clearable_description_256.ClearableDescription_256"
        ] = None,
        extension_defaults: Optional[
            "capo_cloudextensions.types.extension_defaults.ExtensionDefaults"
        ] = None,
    ) -> "capo_cloudextensions.types.update_profile_output.UpdateProfileOutput":
        """Updates a profile's mutable properties. Only provided fields are changed; omitted fields remain unchanged.

        Args:
            identifier (str): The identifier (id or name) of the profile to update.
            name (str, optional): The new name of the profile. Must be unique within the account.
            description (str, optional): A human-readable description of the profile's purpose or target environment. An empty string removes the description.
            extension_defaults (capo_cloudextensions.types.extension_defaults.ExtensionDefaults, optional): Default values used by the extensions in this profile. These can be overridden at the profile entry level.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.update_profile_input.UpdateProfileInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.update_profile_output.UpdateProfileOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.update_profile

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.update_profile.async_update_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudextensions.types.update_profile_input.UpdateProfileInput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.update_profile_input

            return capo_cloudextensions.types.update_profile_input.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudextensions.types.update_profile_output.UpdateProfileOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.update_profile_output

            return capo_cloudextensions.types.update_profile_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateProfile",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudextensions.types.update_profile_input.UpdateProfileInput = {
            "identifier": identifier
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if extension_defaults is not None:
            input_["extension_defaults"] = extension_defaults

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_profile(
        self,
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
    ) -> None:
        """Deletes a profile and its profile entries.

        Args:
            identifier (str): The identifier (id or name) of the profile to delete.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.delete_profile_input.DeleteProfileInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_cloudextensions._operations.control_plane.delete_profile

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.delete_profile.async_delete_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("DeleteProfile")
        )
        input_: capo_cloudextensions.types.delete_profile_input.DeleteProfileInput = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_profiles(
        self,
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        name: Optional["capo_cloudextensions.types.string_1_32.String_1_32"] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_profiles_output.ListProfilesOutput":
        """Lists profiles in the account, optionally filtered by name.

        Args:
            name (str, optional): Optional filter to match profiles by name.
            max_results (int, optional): The maximum number of profiles to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.list_profiles_input.ListProfilesInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.list_profiles_output.ListProfilesOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_profiles

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.list_profiles.async_list_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("ListProfiles")
        )
        input_: capo_cloudextensions.types.list_profiles_input.ListProfilesInput = {}
        if name is not None:
            input_["name"] = name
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
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        name: Optional["capo_cloudextensions.types.string_1_32.String_1_32"] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_cloudextensions.types.profile_summary.ProfileSummary]":
        _token = next_token
        while True:
            _response = await self.list_profiles(
                config_overrides=config_overrides,
                name=name,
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

    async def create_profile_entry(
        self,
        profile_identifier: "capo_cloudextensions.types.identifier.Identifier",
        extension_identifier: "capo_cloudextensions.types.extension_id.ExtensionId",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        client_token: Optional[
            "capo_cloudextensions.types.client_token.ClientToken"
        ] = None,
        name: Optional["capo_cloudextensions.types.name.Name"] = None,
        description: Optional[
            "capo_cloudextensions.types.description_256.Description_256"
        ] = None,
        interfaces: Optional[
            "capo_cloudextensions.types.interface_options_map.InterfaceOptionsMap"
        ] = None,
        execution_role: Optional["capo_cloudextensions.types.role_arn.RoleArn"] = None,
        version_policy: Optional[
            "capo_cloudextensions.types.version_policy.VersionPolicy"
        ] = None,
        settings: Optional["capo_cloudextensions.types.settings.Settings"] = None,
        approve: Optional[
            "capo_cloudextensions.types.capability_path_list.CapabilityPathList"
        ] = None,
        tags: Optional["capo_cloudextensions.types.tag_map.TagMap"] = None,
    ) -> "capo_cloudextensions.types.create_profile_entry_output.CreateProfileEntryOutput":
        """Creates a profile entry that binds an extension to a profile. The extension must exist and the profile must not already have an entry for that extension.

        Args:
            profile_identifier (str): The identifier (id or name) of the profile to bind the extension to.
            extension_identifier (str): The id of the extension to bind, such as aws:secretsmanager.
            name (str, optional): The entry's name, unique within the profile. Defaults to the name in the extension's id.
            description (str, optional): A description of the entry's purpose.
            interfaces (dict[str, capo_cloudextensions.types.interface_options.InterfaceOptions], optional): Per-interface options, keyed by the id of an interface the extension declares.
            execution_role (str, optional): The IAM role an extension assumes when calling AWS services. The role must be assumable by the Cloud Extensions Runtime's principal.
            version_policy (capo_cloudextensions.types.version_policy.VersionPolicy, optional): Controls which extension version this entry tracks and how it adopts new releases.
            settings (object, optional): The setting values to use for this extension, as free-form JSON. Keys are the extension's setting ids and the values are validated against the extension's settings definitions. A setting that is omitted or null takes its default, if it has one. A null inside an array is rejected.
            approve (list[str], optional): A list of capability paths to approve. Each path must correspond to a capability instance declared by the extension.
            tags (dict[str, str], optional): Tags to assign to the profile entry.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would exceed a service quota for the account.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.create_profile_entry_input.CreateProfileEntryInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.create_profile_entry_output.CreateProfileEntryOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.create_profile_entry

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.create_profile_entry.async_create_profile_entry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudextensions.types.create_profile_entry_input.CreateProfileEntryInput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.create_profile_entry_input

            return (
                capo_cloudextensions.types.create_profile_entry_input.redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_cloudextensions.types.create_profile_entry_output.CreateProfileEntryOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.create_profile_entry_output

            return (
                capo_cloudextensions.types.create_profile_entry_output.redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "CreateProfileEntry",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudextensions.types.create_profile_entry_input.CreateProfileEntryInput = {
            "profile_identifier": profile_identifier,
            "extension_identifier": extension_identifier,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if interfaces is not None:
            input_["interfaces"] = interfaces
        if execution_role is not None:
            input_["execution_role"] = execution_role
        if version_policy is not None:
            input_["version_policy"] = version_policy
        if settings is not None:
            input_["settings"] = settings
        if approve is not None:
            input_["approve"] = approve
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_profile_entry(
        self,
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        profile_identifier: "capo_cloudextensions.types.identifier.Identifier",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
    ) -> "capo_cloudextensions.types.get_profile_entry_output.GetProfileEntryOutput":
        """Retrieves a profile entry by its profile identifier and entry identifier.

        Args:
            identifier (str): The identifier (id or name) of the profile entry.
            profile_identifier (str): The identifier of the owning profile.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.get_profile_entry_input.GetProfileEntryInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.get_profile_entry_output.GetProfileEntryOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.get_profile_entry

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.get_profile_entry.async_get_profile_entry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudextensions.types.get_profile_entry_output.GetProfileEntryOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.get_profile_entry_output

            return capo_cloudextensions.types.get_profile_entry_output.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("GetProfileEntry", redact_output=_redact_output),
        )
        input_: capo_cloudextensions.types.get_profile_entry_input.GetProfileEntryInput = {
            "identifier": identifier,
            "profile_identifier": profile_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_profile_entry(
        self,
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        profile_identifier: "capo_cloudextensions.types.identifier.Identifier",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        name: Optional["capo_cloudextensions.types.name.Name"] = None,
        description: Optional[
            "capo_cloudextensions.types.clearable_description_256.ClearableDescription_256"
        ] = None,
        interfaces: Optional[
            "capo_cloudextensions.types.interface_options_map.InterfaceOptionsMap"
        ] = None,
        execution_role: Optional[
            "capo_cloudextensions.types.clearable_role_arn.ClearableRoleArn"
        ] = None,
        version_policy: Optional[
            "capo_cloudextensions.types.version_policy.VersionPolicy"
        ] = None,
        settings: Optional["capo_cloudextensions.types.settings.Settings"] = None,
        approve: Optional[
            "capo_cloudextensions.types.capability_path_list.CapabilityPathList"
        ] = None,
    ) -> "capo_cloudextensions.types.update_profile_entry_output.UpdateProfileEntryOutput":
        """Updates a profile entry's configuration. Only provided fields are changed; omitted fields remain unchanged.

        Args:
            identifier (str): The identifier of the profile entry
            profile_identifier (str): The identifier of the owning profile.
            name (str, optional): A new name for the entry, unique within the profile.
            description (str, optional): A new description of the entry's purpose. An empty string removes the description.
            interfaces (dict[str, capo_cloudextensions.types.interface_options.InterfaceOptions], optional): Per-interface options, keyed by the id of an interface the extension declares.
            execution_role (str, optional): The IAM role an extension assumes when calling AWS services. The role must be assumable by the Cloud Extensions Runtime's principal. An empty string removes the entry's role, so the profile's default applies.
            version_policy (capo_cloudextensions.types.version_policy.VersionPolicy, optional): Controls which extension version this entry tracks and how it adopts new releases.
            settings (object, optional): Changes to the entry's setting values, applied as a JSON merge patch (RFC 7396). An omitted setting is unchanged, null removes a setting so it takes its default if it has one, an object merges into a group's stored values, and any other value replaces the stored one. An array replaces the whole stored array, and a null inside an array is rejected. Keys are the extension's setting ids and the merged values are validated against the extension's settings definitions.
            approve (list[str], optional): The complete list of capability paths to approve, replacing the entry's current approvals. A capability left out of the list is no longer approved. Omit approve to keep the current approvals.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.update_profile_entry_input.UpdateProfileEntryInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.update_profile_entry_output.UpdateProfileEntryOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.update_profile_entry

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.update_profile_entry.async_update_profile_entry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudextensions.types.update_profile_entry_input.UpdateProfileEntryInput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.update_profile_entry_input

            return (
                capo_cloudextensions.types.update_profile_entry_input.redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_cloudextensions.types.update_profile_entry_output.UpdateProfileEntryOutput",
        ) -> dict[str, Any]:
            import capo_cloudextensions.types.update_profile_entry_output

            return (
                capo_cloudextensions.types.update_profile_entry_output.redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateProfileEntry",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudextensions.types.update_profile_entry_input.UpdateProfileEntryInput = {
            "identifier": identifier,
            "profile_identifier": profile_identifier,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if interfaces is not None:
            input_["interfaces"] = interfaces
        if execution_role is not None:
            input_["execution_role"] = execution_role
        if version_policy is not None:
            input_["version_policy"] = version_policy
        if settings is not None:
            input_["settings"] = settings
        if approve is not None:
            input_["approve"] = approve

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_profile_entry(
        self,
        identifier: "capo_cloudextensions.types.identifier.Identifier",
        profile_identifier: "capo_cloudextensions.types.identifier.Identifier",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
    ) -> None:
        """Removes a profile entry, unbinding the extension from the profile.

        Args:
            identifier (str): The identifier of the profile entry.
            profile_identifier (str): The identifier of the owning profile.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.delete_profile_entry_input.DeleteProfileEntryInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_cloudextensions._operations.control_plane.delete_profile_entry

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.delete_profile_entry.async_delete_profile_entry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("DeleteProfileEntry")
        )
        input_: capo_cloudextensions.types.delete_profile_entry_input.DeleteProfileEntryInput = {
            "identifier": identifier,
            "profile_identifier": profile_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_profile_entries(
        self,
        profile_identifier: "capo_cloudextensions.types.identifier.Identifier",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "capo_cloudextensions.types.list_profile_entries_output.ListProfileEntriesOutput":
        """Lists profile entries for a given profile.

        Args:
            profile_identifier (str): The identifier of the profile whose entries to list.
            max_results (int, optional): The maximum number of profile entries to return in one page.
            next_token (str, optional): The token returned by a previous call, to retrieve the next page of results.

        Raises:
            capo_cloudextensions.errors.access_denied_exception.AccessDeniedException: The caller does not have permission to perform the operation.
            capo_cloudextensions.errors.internal_server_exception.InternalServerException: The service couldn't process the request because of an internal error. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.throttling_exception.ThrottlingException: The request rate exceeded a limit. Retry with capped exponential backoff and jitter.
            capo_cloudextensions.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist or the caller does not have permission to access it.
            capo_cloudextensions.errors.validation_exception.ValidationException: The request was malformed or contained invalid parameter values.
            capo_cloudextensions.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudextensions.types.list_profile_entries_input.ListProfileEntriesInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudextensions.types.list_profile_entries_output.ListProfileEntriesOutput"
        ]:
            import capo_cloudextensions._operations.control_plane.list_profile_entries

            (
                output,
                http_response,
            ) = await capo_cloudextensions._operations.control_plane.list_profile_entries.async_list_profile_entries(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("ListProfileEntries")
        )
        input_: capo_cloudextensions.types.list_profile_entries_input.ListProfileEntriesInput = {
            "profile_identifier": profile_identifier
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

    async def iter_list_profile_entries(
        self,
        profile_identifier: "capo_cloudextensions.types.identifier.Identifier",
        *,
        config_overrides: Optional[AsyncCloudExtensionsClientConfig] = None,
        max_results: Optional[
            "capo_cloudextensions.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_cloudextensions.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_cloudextensions.types.profile_entry_summary.ProfileEntrySummary]":
        _token = next_token
        while True:
            _response = await self.list_profile_entries(
                profile_identifier=profile_identifier,
                config_overrides=config_overrides,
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
