"""Generated from Smithy shape ``com.amazonaws.cloudfrontkeyvaluestore#CloudFrontKeyValueStore``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_cloudfront_keyvaluestore._auth._signers
import capo_cloudfront_keyvaluestore._auth._sigv4
from capo_cloudfront_keyvaluestore._auth._identity import Credentials
from capo_cloudfront_keyvaluestore._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_cloudfront_keyvaluestore._auth._zapros_handler import AuthMiddleware
from capo_cloudfront_keyvaluestore._pagination import resolve_path as _resolve_path
from capo_cloudfront_keyvaluestore._services._aws_config import aaws_config
from capo_cloudfront_keyvaluestore._services._pipeline import (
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
    import capo_cloudfront_keyvaluestore.types.delete_key_request
    import capo_cloudfront_keyvaluestore.types.delete_key_requests_list
    import capo_cloudfront_keyvaluestore.types.delete_key_response
    import capo_cloudfront_keyvaluestore.types.describe_key_value_store_request
    import capo_cloudfront_keyvaluestore.types.describe_key_value_store_response
    import capo_cloudfront_keyvaluestore.types.etag
    import capo_cloudfront_keyvaluestore.types.get_key_request
    import capo_cloudfront_keyvaluestore.types.get_key_response
    import capo_cloudfront_keyvaluestore.types.key
    import capo_cloudfront_keyvaluestore.types.kvs_arn
    import capo_cloudfront_keyvaluestore.types.list_keys_request
    import capo_cloudfront_keyvaluestore.types.list_keys_response
    import capo_cloudfront_keyvaluestore.types.list_keys_response_list_item
    import capo_cloudfront_keyvaluestore.types.put_key_request
    import capo_cloudfront_keyvaluestore.types.put_key_requests_list
    import capo_cloudfront_keyvaluestore.types.put_key_response
    import capo_cloudfront_keyvaluestore.types.update_keys_request
    import capo_cloudfront_keyvaluestore.types.update_keys_response
    import capo_cloudfront_keyvaluestore.types.value


class AsyncCloudFrontKeyValueStoreClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncCloudFrontKeyValueStoreClient:
    """A client for the ``CloudFrontKeyValueStore`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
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
        self._config = AsyncCloudFrontKeyValueStoreClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncCloudFrontKeyValueStoreClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncCloudFrontKeyValueStoreClientConfig = config_overrides or {}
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
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def delete_key(
        self,
        *,
        kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN",
        key: "capo_cloudfront_keyvaluestore.types.key.Key",
        if_match: "capo_cloudfront_keyvaluestore.types.etag.Etag",
        config_overrides: Optional[AsyncCloudFrontKeyValueStoreClientConfig] = None,
    ) -> "capo_cloudfront_keyvaluestore.types.delete_key_response.DeleteKeyResponse":
        """<p>Deletes the key-value pair specified by the key.</p>

        Args:
            kvs_arn (str): <p>The Amazon Resource Name (ARN) of the key value store.</p>
            key (str): <p>The key to delete.</p>
            if_match (str): <p>The current version (<code>ETag</code>) of the key value store that you are deleting keys from, which you can get by using the <code>DescribeKeyValueStore</code> API operation.</p>

        Raises:
            capo_cloudfront_keyvaluestore.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_cloudfront_keyvaluestore.errors.conflict_exception.ConflictException: <p>Resource is not in expected state.</p>
            capo_cloudfront_keyvaluestore.errors.internal_server_exception.InternalServerException: <p>Internal server error.</p>
            capo_cloudfront_keyvaluestore.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource was not found.</p>
            capo_cloudfront_keyvaluestore.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Limit exceeded.</p>
            capo_cloudfront_keyvaluestore.errors.validation_exception.ValidationException: <p>Validation failed.</p>
            capo_cloudfront_keyvaluestore.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete 'key1' from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

            >>> await client.delete_key(key='key1', kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58', if_match='KV0AB12C3DEF456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudfront_keyvaluestore.types.delete_key_request.DeleteKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudfront_keyvaluestore.types.delete_key_response.DeleteKeyResponse"
        ]:
            import capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.delete_key

            (
                output,
                http_response,
            ) = await capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.delete_key.async_delete_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteKey")
        )
        input_: capo_cloudfront_keyvaluestore.types.delete_key_request.DeleteKeyRequest = {
            "kvs_arn": kvs_arn,
            "key": key,
            "if_match": if_match,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_key_value_store(
        self,
        *,
        kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN",
        config_overrides: Optional[AsyncCloudFrontKeyValueStoreClientConfig] = None,
    ) -> "capo_cloudfront_keyvaluestore.types.describe_key_value_store_response.DescribeKeyValueStoreResponse":
        """<p>Returns metadata information about the key value store.</p>

        Args:
            kvs_arn (str): <p>The Amazon Resource Name (ARN) of the key value store.</p>

        Raises:
            capo_cloudfront_keyvaluestore.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_cloudfront_keyvaluestore.errors.conflict_exception.ConflictException: <p>Resource is not in expected state.</p>
            capo_cloudfront_keyvaluestore.errors.internal_server_exception.InternalServerException: <p>Internal server error.</p>
            capo_cloudfront_keyvaluestore.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource was not found.</p>
            capo_cloudfront_keyvaluestore.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Describe the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

            >>> await client.describe_key_value_store(kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58')
            Describe the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-1234a9d35678'

            >>> await client.describe_key_value_store(kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-1234a9d35678')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudfront_keyvaluestore.types.describe_key_value_store_request.DescribeKeyValueStoreRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudfront_keyvaluestore.types.describe_key_value_store_response.DescribeKeyValueStoreResponse"
        ]:
            import capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.describe_key_value_store

            (
                output,
                http_response,
            ) = await capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.describe_key_value_store.async_describe_key_value_store(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeKeyValueStore")
        )
        input_: capo_cloudfront_keyvaluestore.types.describe_key_value_store_request.DescribeKeyValueStoreRequest = {
            "kvs_arn": kvs_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_key(
        self,
        *,
        kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN",
        key: "capo_cloudfront_keyvaluestore.types.key.Key",
        config_overrides: Optional[AsyncCloudFrontKeyValueStoreClientConfig] = None,
    ) -> "capo_cloudfront_keyvaluestore.types.get_key_response.GetKeyResponse":
        """<p>Returns a key-value pair.</p>

        Args:
            kvs_arn (str): <p>The Amazon Resource Name (ARN) of the key value store.</p>
            key (str): <p>The key to get.</p>

        Raises:
            capo_cloudfront_keyvaluestore.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_cloudfront_keyvaluestore.errors.conflict_exception.ConflictException: <p>Resource is not in expected state.</p>
            capo_cloudfront_keyvaluestore.errors.internal_server_exception.InternalServerException: <p>Internal server error.</p>
            capo_cloudfront_keyvaluestore.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource was not found.</p>
            capo_cloudfront_keyvaluestore.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get 'key1' from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

            >>> await client.get_key(key='key1', kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudfront_keyvaluestore.types.get_key_request.GetKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudfront_keyvaluestore.types.get_key_response.GetKeyResponse"
        ]:
            import capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.get_key

            (
                output,
                http_response,
            ) = await capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.get_key.async_get_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudfront_keyvaluestore.types.get_key_response.GetKeyResponse",
        ) -> dict[str, Any]:
            import capo_cloudfront_keyvaluestore.types.get_key_response

            return (
                capo_cloudfront_keyvaluestore.types.get_key_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetKey", redact_output=_redact_output)
        )
        input_: capo_cloudfront_keyvaluestore.types.get_key_request.GetKeyRequest = {
            "kvs_arn": kvs_arn,
            "key": key,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_keys(
        self,
        *,
        kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN",
        config_overrides: Optional[AsyncCloudFrontKeyValueStoreClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_cloudfront_keyvaluestore.types.list_keys_response.ListKeysResponse":
        """<p>Returns a list of key-value pairs.</p>

        Args:
            kvs_arn (str): <p>The Amazon Resource Name (ARN) of the key value store.</p>
            next_token (str, optional): <p>If <code>nextToken</code> is returned in the response, there are more results available. Make the next call using the returned token to retrieve the next page.</p>
            max_results (int, optional): <p>Maximum number of results that are returned per call. The default is 10 and maximum allowed page is 50.</p>

        Raises:
            capo_cloudfront_keyvaluestore.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_cloudfront_keyvaluestore.errors.conflict_exception.ConflictException: <p>Resource is not in expected state.</p>
            capo_cloudfront_keyvaluestore.errors.internal_server_exception.InternalServerException: <p>Internal server error.</p>
            capo_cloudfront_keyvaluestore.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource was not found.</p>
            capo_cloudfront_keyvaluestore.errors.validation_exception.ValidationException: <p>Validation failed.</p>
            capo_cloudfront_keyvaluestore.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List keys in the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

            >>> await client.list_keys(kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58', max_results=3)
            List the next page in the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

            >>> await client.list_keys(kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58', max_results=3, next_token='hVTTZndkpBZ0VRZ0R1RF')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudfront_keyvaluestore.types.list_keys_request.ListKeysRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudfront_keyvaluestore.types.list_keys_response.ListKeysResponse"
        ]:
            import capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.list_keys

            (
                output,
                http_response,
            ) = await capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.list_keys.async_list_keys(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudfront_keyvaluestore.types.list_keys_response.ListKeysResponse",
        ) -> dict[str, Any]:
            import capo_cloudfront_keyvaluestore.types.list_keys_response

            return capo_cloudfront_keyvaluestore.types.list_keys_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListKeys", redact_output=_redact_output)
        )
        input_: capo_cloudfront_keyvaluestore.types.list_keys_request.ListKeysRequest = {
            "kvs_arn": kvs_arn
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

    async def iter_list_keys(
        self,
        *,
        kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN",
        config_overrides: Optional[AsyncCloudFrontKeyValueStoreClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_cloudfront_keyvaluestore.types.list_keys_response_list_item.ListKeysResponseListItem]":
        _token = next_token
        while True:
            _response = await self.list_keys(
                config_overrides=config_overrides,
                kvs_arn=kvs_arn,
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

    async def put_key(
        self,
        *,
        key: "capo_cloudfront_keyvaluestore.types.key.Key",
        value: "capo_cloudfront_keyvaluestore.types.value.Value",
        kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN",
        if_match: "capo_cloudfront_keyvaluestore.types.etag.Etag",
        config_overrides: Optional[AsyncCloudFrontKeyValueStoreClientConfig] = None,
    ) -> "capo_cloudfront_keyvaluestore.types.put_key_response.PutKeyResponse":
        """<p>Creates a new key-value pair or replaces the value of an existing key.</p>

        Args:
            key (str): <p>The key to put.</p>
            value (str): <p>The value to put.</p>
            kvs_arn (str): <p>The Amazon Resource Name (ARN) of the key value store.</p>
            if_match (str): <p>The current version (<code>ETag</code>) of the key value store that you are putting keys into, which you can get by using the <code>DescribeKeyValueStore</code> API operation.</p>

        Raises:
            capo_cloudfront_keyvaluestore.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_cloudfront_keyvaluestore.errors.conflict_exception.ConflictException: <p>Resource is not in expected state.</p>
            capo_cloudfront_keyvaluestore.errors.internal_server_exception.InternalServerException: <p>Internal server error.</p>
            capo_cloudfront_keyvaluestore.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource was not found.</p>
            capo_cloudfront_keyvaluestore.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Limit exceeded.</p>
            capo_cloudfront_keyvaluestore.errors.validation_exception.ValidationException: <p>Validation failed.</p>
            capo_cloudfront_keyvaluestore.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Put 'key1' with 'value1' into the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

            >>> await client.put_key(key='key1', value='value1', kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58', if_match='KV0AB12C3DEF456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudfront_keyvaluestore.types.put_key_request.PutKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudfront_keyvaluestore.types.put_key_response.PutKeyResponse"
        ]:
            import capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.put_key

            (
                output,
                http_response,
            ) = await capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.put_key.async_put_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudfront_keyvaluestore.types.put_key_request.PutKeyRequest",
        ) -> dict[str, Any]:
            import capo_cloudfront_keyvaluestore.types.put_key_request

            return (
                capo_cloudfront_keyvaluestore.types.put_key_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutKey", redact_input=_redact_input)
        )
        input_: capo_cloudfront_keyvaluestore.types.put_key_request.PutKeyRequest = {
            "key": key,
            "value": value,
            "kvs_arn": kvs_arn,
            "if_match": if_match,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_keys(
        self,
        *,
        kvs_arn: "capo_cloudfront_keyvaluestore.types.kvs_arn.KvsARN",
        if_match: "capo_cloudfront_keyvaluestore.types.etag.Etag",
        config_overrides: Optional[AsyncCloudFrontKeyValueStoreClientConfig] = None,
        puts: Optional[
            "capo_cloudfront_keyvaluestore.types.put_key_requests_list.PutKeyRequestsList"
        ] = None,
        deletes: Optional[
            "capo_cloudfront_keyvaluestore.types.delete_key_requests_list.DeleteKeyRequestsList"
        ] = None,
    ) -> "capo_cloudfront_keyvaluestore.types.update_keys_response.UpdateKeysResponse":
        """<p>Puts or deletes multiple key-value pairs in a single, all-or-nothing operation.</p>

        Args:
            kvs_arn (str): <p>The Amazon Resource Name (ARN) of the key value store.</p>
            if_match (str): <p>The current version (<code>ETag</code>) of the key value store that you are updating keys of, which you can get by using the <code>DescribeKeyValueStore</code> API operation.</p>
            puts (list[capo_cloudfront_keyvaluestore.types.put_key_request_list_item.PutKeyRequestListItem], optional): <p>List of key-value pairs to put.</p>
            deletes (list[capo_cloudfront_keyvaluestore.types.delete_key_request_list_item.DeleteKeyRequestListItem], optional): <p>List of keys to delete.</p>

        Raises:
            capo_cloudfront_keyvaluestore.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_cloudfront_keyvaluestore.errors.conflict_exception.ConflictException: <p>Resource is not in expected state.</p>
            capo_cloudfront_keyvaluestore.errors.internal_server_exception.InternalServerException: <p>Internal server error.</p>
            capo_cloudfront_keyvaluestore.errors.resource_not_found_exception.ResourceNotFoundException: <p>Resource was not found.</p>
            capo_cloudfront_keyvaluestore.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Limit exceeded.</p>
            capo_cloudfront_keyvaluestore.errors.validation_exception.ValidationException: <p>Validation failed.</p>
            capo_cloudfront_keyvaluestore.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Put 2 keys into the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

            >>> await client.update_keys(kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58', if_match='KV0AB12C3DEF456', puts=[{'Key': 'key1', 'Value': 'value1'}, {'Key': 'key2', 'Value': 'value2'}])
            Delete 2 keys from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

            >>> await client.update_keys(kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58', if_match='KV0AB12C3DEF456', deletes=[{'Key': 'key1'}, {'Key': 'key2'}])
            Put 2 keys into and delete 1 key from the key value store with ARN 'arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58'

            >>> await client.update_keys(kvs_arn='arn:aws:cloudfront::123456789012:key-value-store/327284aa-bcd5-499f-a3ff-26b9a9d31b58', if_match='KV0AB12C3DEF456', puts=[{'Key': 'key1', 'Value': 'value1'}, {'Key': 'key2', 'Value': 'value2'}], deletes=[{'Key': 'key3'}, {'Key': 'key4'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudfront_keyvaluestore.types.update_keys_request.UpdateKeysRequest]",
        ) -> AsyncOperationResponse[
            "capo_cloudfront_keyvaluestore.types.update_keys_response.UpdateKeysResponse"
        ]:
            import capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.update_keys

            (
                output,
                http_response,
            ) = await capo_cloudfront_keyvaluestore._operations.cloud_front_key_value_store.update_keys.async_update_keys(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudfront_keyvaluestore.types.update_keys_request.UpdateKeysRequest",
        ) -> dict[str, Any]:
            import capo_cloudfront_keyvaluestore.types.update_keys_request

            return capo_cloudfront_keyvaluestore.types.update_keys_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateKeys", redact_input=_redact_input)
        )
        input_: capo_cloudfront_keyvaluestore.types.update_keys_request.UpdateKeysRequest = {
            "kvs_arn": kvs_arn,
            "if_match": if_match,
        }
        if puts is not None:
            input_["puts"] = puts
        if deletes is not None:
            input_["deletes"] = deletes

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
