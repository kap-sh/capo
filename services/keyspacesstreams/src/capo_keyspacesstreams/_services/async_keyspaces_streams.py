"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#KeyspacesStreams``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_keyspacesstreams._auth._signers
import capo_keyspacesstreams._auth._sigv4
from capo_keyspacesstreams._auth._identity import Credentials
from capo_keyspacesstreams._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_keyspacesstreams._auth._zapros_handler import AuthMiddleware
from capo_keyspacesstreams._pagination import resolve_path as _resolve_path
from capo_keyspacesstreams._services._aws_config import aaws_config
from capo_keyspacesstreams._services._pipeline import (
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
    import capo_keyspacesstreams.types.get_records_input
    import capo_keyspacesstreams.types.get_records_output
    import capo_keyspacesstreams.types.get_shard_iterator_input
    import capo_keyspacesstreams.types.get_shard_iterator_output
    import capo_keyspacesstreams.types.get_stream_input
    import capo_keyspacesstreams.types.get_stream_output
    import capo_keyspacesstreams.types.keyspace_name
    import capo_keyspacesstreams.types.list_streams_input
    import capo_keyspacesstreams.types.list_streams_output
    import capo_keyspacesstreams.types.sequence_number
    import capo_keyspacesstreams.types.shard
    import capo_keyspacesstreams.types.shard_filter
    import capo_keyspacesstreams.types.shard_id
    import capo_keyspacesstreams.types.shard_id_token
    import capo_keyspacesstreams.types.shard_iterator
    import capo_keyspacesstreams.types.shard_iterator_type
    import capo_keyspacesstreams.types.stream
    import capo_keyspacesstreams.types.stream_arn
    import capo_keyspacesstreams.types.stream_arn_token
    import capo_keyspacesstreams.types.table_name


class AsyncKeyspacesStreamsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncKeyspacesStreamsClient:
    """A client for the ``KeyspacesStreams`` service.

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
        self._config = AsyncKeyspacesStreamsClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncKeyspacesStreamsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncKeyspacesStreamsClientConfig = config_overrides or {}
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

    async def get_records(
        self,
        *,
        shard_iterator: "capo_keyspacesstreams.types.shard_iterator.ShardIterator",
        config_overrides: Optional[AsyncKeyspacesStreamsClientConfig] = None,
        max_results: Optional[int] = None,
    ) -> "capo_keyspacesstreams.types.get_records_output.GetRecordsOutput":
        """<p>Retrieves data records from a specified shard in an Amazon Keyspaces data stream. This operation returns a collection of data records from the shard, including the primary key columns and information about modifications made to the captured table data. Each record represents a single data modification in the Amazon Keyspaces table and includes metadata about when the change occurred.</p>

        Args:
            shard_iterator (str): <p> The unique identifier of the shard iterator. A shard iterator specifies the position in the shard from which you want to start reading data records sequentially. You obtain this value by calling the <code>GetShardIterator </code> operation. Each shard iterator is valid for 15 minutes after creation. </p>
            max_results (int, optional): <p> The maximum number of records to return in a single <code>GetRecords</code> request. The default value is 100. You can specify a limit between 1 and 1000, but the actual number returned might be less than the specified maximum if the size of the data for the returned records exceeds the internal size limit. </p>

        Raises:
            capo_keyspacesstreams.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access permissions to perform this operation. </p> <p>This exception occurs when your IAM user or role lacks the required permissions to access the Amazon Keyspaces resource or perform the requested action. Check your IAM policies and ensure they grant the necessary permissions.</p>
            capo_keyspacesstreams.errors.internal_server_exception.InternalServerException: <p>The Amazon Keyspaces service encountered an unexpected error while processing the request. </p> <p>This internal server error is not related to your request parameters. Retry your request after a brief delay. If the issue persists, contact Amazon Web Services Support with details of your request to help identify and resolve the problem.</p>
            capo_keyspacesstreams.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource doesn't exist or could not be found. </p> <p>This exception occurs when you attempt to access a keyspace, table, stream, or other Amazon Keyspaces resource that doesn't exist or that has been deleted. Verify that the resource identifier is correct and that the resource exists in your account.</p>
            capo_keyspacesstreams.errors.throttling_exception.ThrottlingException: <p>The request rate is too high and exceeds the service's throughput limits. </p> <p>This exception occurs when you send too many requests in a short period of time. Implement exponential backoff in your retry strategy to handle this exception. Reducing your request frequency or distributing requests more evenly can help avoid throughput exceptions.</p> <p>This exception can also occur when more than two processes are reading from the same stream shard at the same time. Ensure that only one process reads from a stream shard at the same time. </p>
            capo_keyspacesstreams.errors.validation_exception.ValidationException: <p>The request validation failed because one or more input parameters failed validation. </p> <p>This exception occurs when there are syntax errors in the request, field constraints are violated, or required parameters are missing. To help you fix the issue, the exception message provides details about which parameter failed and why.</p>
            capo_keyspacesstreams.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_keyspacesstreams.types.get_records_input.GetRecordsInput]",
        ) -> AsyncOperationResponse[
            "capo_keyspacesstreams.types.get_records_output.GetRecordsOutput"
        ]:
            import capo_keyspacesstreams._operations.keyspaces_streams.get_records

            (
                output,
                http_response,
            ) = await capo_keyspacesstreams._operations.keyspaces_streams.get_records.async_get_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRecords")
        )
        input_: capo_keyspacesstreams.types.get_records_input.GetRecordsInput = {
            "shard_iterator": shard_iterator
        }
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_shard_iterator(
        self,
        *,
        stream_arn: "capo_keyspacesstreams.types.stream_arn.StreamArn",
        shard_id: "capo_keyspacesstreams.types.shard_id.ShardId",
        shard_iterator_type: "capo_keyspacesstreams.types.shard_iterator_type.ShardIteratorType",
        config_overrides: Optional[AsyncKeyspacesStreamsClientConfig] = None,
        sequence_number: Optional[
            "capo_keyspacesstreams.types.sequence_number.SequenceNumber"
        ] = None,
    ) -> "capo_keyspacesstreams.types.get_shard_iterator_output.GetShardIteratorOutput":
        """<p>Returns a shard iterator that serves as a bookmark for reading data from a specific position in an Amazon Keyspaces data stream's shard. The shard iterator specifies the shard position from which to start reading data records sequentially. You can specify whether to begin reading at the latest record, the oldest record, or at a particular sequence number within the shard.</p>

        Args:
            stream_arn (str): <p> The Amazon Resource Name (ARN) of the stream for which to get the shard iterator. The ARN uniquely identifies the stream within Amazon Keyspaces. </p>
            shard_id (str): <p> The identifier of the shard within the stream. The shard ID uniquely identifies a subset of the stream's data records that you want to access. </p>
            shard_iterator_type (capo_keyspacesstreams.types.shard_iterator_type.ShardIteratorType): <p> Determines how the shard iterator is positioned. Must be one of the following: </p> <ul> <li> <p> <code>TRIM_HORIZON</code> - Start reading at the last untrimmed record in the shard, which is the oldest data record in the shard.</p> </li> <li> <p> <code>AT_SEQUENCE_NUMBER</code> - Start reading exactly from the specified sequence number.</p> </li> <li> <p> <code>AFTER_SEQUENCE_NUMBER</code> - Start reading right after the specified sequence number. </p> </li> <li> <p> <code>LATEST</code> - Start reading just after the most recent record in the shard, so that you always read the most recent data. </p> </li> </ul>
            sequence_number (str, optional): <p> The sequence number of the data record in the shard from which to start reading. Required if <code>ShardIteratorType</code> is <code>AT_SEQUENCE_NUMBER</code> or <code>AFTER_SEQUENCE_NUMBER</code>. This parameter is ignored for other iterator types. </p>

        Raises:
            capo_keyspacesstreams.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access permissions to perform this operation. </p> <p>This exception occurs when your IAM user or role lacks the required permissions to access the Amazon Keyspaces resource or perform the requested action. Check your IAM policies and ensure they grant the necessary permissions.</p>
            capo_keyspacesstreams.errors.internal_server_exception.InternalServerException: <p>The Amazon Keyspaces service encountered an unexpected error while processing the request. </p> <p>This internal server error is not related to your request parameters. Retry your request after a brief delay. If the issue persists, contact Amazon Web Services Support with details of your request to help identify and resolve the problem.</p>
            capo_keyspacesstreams.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource doesn't exist or could not be found. </p> <p>This exception occurs when you attempt to access a keyspace, table, stream, or other Amazon Keyspaces resource that doesn't exist or that has been deleted. Verify that the resource identifier is correct and that the resource exists in your account.</p>
            capo_keyspacesstreams.errors.throttling_exception.ThrottlingException: <p>The request rate is too high and exceeds the service's throughput limits. </p> <p>This exception occurs when you send too many requests in a short period of time. Implement exponential backoff in your retry strategy to handle this exception. Reducing your request frequency or distributing requests more evenly can help avoid throughput exceptions.</p> <p>This exception can also occur when more than two processes are reading from the same stream shard at the same time. Ensure that only one process reads from a stream shard at the same time. </p>
            capo_keyspacesstreams.errors.validation_exception.ValidationException: <p>The request validation failed because one or more input parameters failed validation. </p> <p>This exception occurs when there are syntax errors in the request, field constraints are violated, or required parameters are missing. To help you fix the issue, the exception message provides details about which parameter failed and why.</p>
            capo_keyspacesstreams.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_keyspacesstreams.types.get_shard_iterator_input.GetShardIteratorInput]",
        ) -> AsyncOperationResponse[
            "capo_keyspacesstreams.types.get_shard_iterator_output.GetShardIteratorOutput"
        ]:
            import capo_keyspacesstreams._operations.keyspaces_streams.get_shard_iterator

            (
                output,
                http_response,
            ) = await capo_keyspacesstreams._operations.keyspaces_streams.get_shard_iterator.async_get_shard_iterator(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetShardIterator")
        )
        input_: capo_keyspacesstreams.types.get_shard_iterator_input.GetShardIteratorInput = {
            "stream_arn": stream_arn,
            "shard_id": shard_id,
            "shard_iterator_type": shard_iterator_type,
        }
        if sequence_number is not None:
            input_["sequence_number"] = sequence_number

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_stream(
        self,
        *,
        stream_arn: "capo_keyspacesstreams.types.stream_arn.StreamArn",
        config_overrides: Optional[AsyncKeyspacesStreamsClientConfig] = None,
        max_results: Optional[int] = None,
        shard_filter: Optional[
            "capo_keyspacesstreams.types.shard_filter.ShardFilter"
        ] = None,
        next_token: Optional[
            "capo_keyspacesstreams.types.shard_id_token.ShardIdToken"
        ] = None,
    ) -> "capo_keyspacesstreams.types.get_stream_output.GetStreamOutput":
        """<p>Returns detailed information about a specific data capture stream for an Amazon Keyspaces table. The information includes the stream's Amazon Resource Name (ARN), creation time, current status, retention period, shard composition, and associated table details. This operation helps you monitor and manage the configuration of your Amazon Keyspaces data streams.</p>

        Args:
            stream_arn (str): <p> The Amazon Resource Name (ARN) of the stream for which detailed information is requested. This uniquely identifies the specific stream you want to get information about. </p>
            max_results (int, optional): <p> The maximum number of shard objects to return in a single <code>GetStream</code> request. The default value is 100. The minimum value is 1 and the maximum value is 100. </p>
            shard_filter (capo_keyspacesstreams.types.shard_filter.ShardFilter, optional): <p> Optional filter criteria to apply when retrieving shards. You can filter shards based on their parent <code>shardID</code> to get a list of children shards to narrow down the results returned by the <code>GetStream</code> operation. </p>
            next_token (str, optional): <p> An optional pagination token provided by a previous <code>GetStream</code> operation. If this parameter is specified, the response includes only records beyond the token, up to the value specified by <code>MaxResults</code>. </p>

        Raises:
            capo_keyspacesstreams.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access permissions to perform this operation. </p> <p>This exception occurs when your IAM user or role lacks the required permissions to access the Amazon Keyspaces resource or perform the requested action. Check your IAM policies and ensure they grant the necessary permissions.</p>
            capo_keyspacesstreams.errors.internal_server_exception.InternalServerException: <p>The Amazon Keyspaces service encountered an unexpected error while processing the request. </p> <p>This internal server error is not related to your request parameters. Retry your request after a brief delay. If the issue persists, contact Amazon Web Services Support with details of your request to help identify and resolve the problem.</p>
            capo_keyspacesstreams.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource doesn't exist or could not be found. </p> <p>This exception occurs when you attempt to access a keyspace, table, stream, or other Amazon Keyspaces resource that doesn't exist or that has been deleted. Verify that the resource identifier is correct and that the resource exists in your account.</p>
            capo_keyspacesstreams.errors.throttling_exception.ThrottlingException: <p>The request rate is too high and exceeds the service's throughput limits. </p> <p>This exception occurs when you send too many requests in a short period of time. Implement exponential backoff in your retry strategy to handle this exception. Reducing your request frequency or distributing requests more evenly can help avoid throughput exceptions.</p> <p>This exception can also occur when more than two processes are reading from the same stream shard at the same time. Ensure that only one process reads from a stream shard at the same time. </p>
            capo_keyspacesstreams.errors.validation_exception.ValidationException: <p>The request validation failed because one or more input parameters failed validation. </p> <p>This exception occurs when there are syntax errors in the request, field constraints are violated, or required parameters are missing. To help you fix the issue, the exception message provides details about which parameter failed and why.</p>
            capo_keyspacesstreams.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_keyspacesstreams.types.get_stream_input.GetStreamInput]",
        ) -> AsyncOperationResponse[
            "capo_keyspacesstreams.types.get_stream_output.GetStreamOutput"
        ]:
            import capo_keyspacesstreams._operations.keyspaces_streams.get_stream

            (
                output,
                http_response,
            ) = await capo_keyspacesstreams._operations.keyspaces_streams.get_stream.async_get_stream(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetStream")
        )
        input_: capo_keyspacesstreams.types.get_stream_input.GetStreamInput = {
            "stream_arn": stream_arn
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if shard_filter is not None:
            input_["shard_filter"] = shard_filter
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_stream(
        self,
        *,
        stream_arn: "capo_keyspacesstreams.types.stream_arn.StreamArn",
        config_overrides: Optional[AsyncKeyspacesStreamsClientConfig] = None,
        max_results: Optional[int] = None,
        shard_filter: Optional[
            "capo_keyspacesstreams.types.shard_filter.ShardFilter"
        ] = None,
        next_token: Optional[
            "capo_keyspacesstreams.types.shard_id_token.ShardIdToken"
        ] = None,
    ) -> "AsyncIterator[capo_keyspacesstreams.types.shard.Shard]":
        _token = next_token
        while True:
            _response = await self.get_stream(
                config_overrides=config_overrides,
                stream_arn=stream_arn,
                max_results=max_results,
                shard_filter=shard_filter,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("shards",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_streams(
        self,
        *,
        config_overrides: Optional[AsyncKeyspacesStreamsClientConfig] = None,
        keyspace_name: Optional[
            "capo_keyspacesstreams.types.keyspace_name.KeyspaceName"
        ] = None,
        table_name: Optional["capo_keyspacesstreams.types.table_name.TableName"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_keyspacesstreams.types.stream_arn_token.StreamArnToken"
        ] = None,
    ) -> "capo_keyspacesstreams.types.list_streams_output.ListStreamsOutput":
        """<p>Returns a list of all data capture streams associated with your Amazon Keyspaces account or for a specific keyspace or table. The response includes information such as stream ARNs, table associations, creation timestamps, and current status. This operation helps you discover and manage all active data streams in your Amazon Keyspaces environment.</p>

        Args:
            keyspace_name (str, optional): <p> The name of the keyspace for which to list streams. If specified, only streams associated with tables in this keyspace are returned. If omitted, streams from all keyspaces are included in the results. </p>
            table_name (str, optional): <p> The name of the table for which to list streams. Must be used together with <code>keyspaceName</code>. If specified, only streams associated with this specific table are returned. </p>
            max_results (int, optional): <p> The maximum number of streams to return in a single <code>ListStreams</code> request. The default value is 100. The minimum value is 1 and the maximum value is 100. </p>
            next_token (str, optional): <p> An optional pagination token provided by a previous <code>ListStreams</code> operation. If this parameter is specified, the response includes only records beyond the token, up to the value specified by <code>maxResults</code>. </p>

        Raises:
            capo_keyspacesstreams.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access permissions to perform this operation. </p> <p>This exception occurs when your IAM user or role lacks the required permissions to access the Amazon Keyspaces resource or perform the requested action. Check your IAM policies and ensure they grant the necessary permissions.</p>
            capo_keyspacesstreams.errors.internal_server_exception.InternalServerException: <p>The Amazon Keyspaces service encountered an unexpected error while processing the request. </p> <p>This internal server error is not related to your request parameters. Retry your request after a brief delay. If the issue persists, contact Amazon Web Services Support with details of your request to help identify and resolve the problem.</p>
            capo_keyspacesstreams.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource doesn't exist or could not be found. </p> <p>This exception occurs when you attempt to access a keyspace, table, stream, or other Amazon Keyspaces resource that doesn't exist or that has been deleted. Verify that the resource identifier is correct and that the resource exists in your account.</p>
            capo_keyspacesstreams.errors.throttling_exception.ThrottlingException: <p>The request rate is too high and exceeds the service's throughput limits. </p> <p>This exception occurs when you send too many requests in a short period of time. Implement exponential backoff in your retry strategy to handle this exception. Reducing your request frequency or distributing requests more evenly can help avoid throughput exceptions.</p> <p>This exception can also occur when more than two processes are reading from the same stream shard at the same time. Ensure that only one process reads from a stream shard at the same time. </p>
            capo_keyspacesstreams.errors.validation_exception.ValidationException: <p>The request validation failed because one or more input parameters failed validation. </p> <p>This exception occurs when there are syntax errors in the request, field constraints are violated, or required parameters are missing. To help you fix the issue, the exception message provides details about which parameter failed and why.</p>
            capo_keyspacesstreams.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_keyspacesstreams.types.list_streams_input.ListStreamsInput]",
        ) -> AsyncOperationResponse[
            "capo_keyspacesstreams.types.list_streams_output.ListStreamsOutput"
        ]:
            import capo_keyspacesstreams._operations.keyspaces_streams.list_streams

            (
                output,
                http_response,
            ) = await capo_keyspacesstreams._operations.keyspaces_streams.list_streams.async_list_streams(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListStreams")
        )
        input_: capo_keyspacesstreams.types.list_streams_input.ListStreamsInput = {}
        if keyspace_name is not None:
            input_["keyspace_name"] = keyspace_name
        if table_name is not None:
            input_["table_name"] = table_name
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

    async def iter_list_streams(
        self,
        *,
        config_overrides: Optional[AsyncKeyspacesStreamsClientConfig] = None,
        keyspace_name: Optional[
            "capo_keyspacesstreams.types.keyspace_name.KeyspaceName"
        ] = None,
        table_name: Optional["capo_keyspacesstreams.types.table_name.TableName"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[
            "capo_keyspacesstreams.types.stream_arn_token.StreamArnToken"
        ] = None,
    ) -> "AsyncIterator[capo_keyspacesstreams.types.stream.Stream]":
        _token = next_token
        while True:
            _response = await self.list_streams(
                config_overrides=config_overrides,
                keyspace_name=keyspace_name,
                table_name=table_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("streams",))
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
