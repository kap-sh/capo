"""Generated from Smithy shape ``com.amazonaws.s3vectors#S3Vectors``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_s3vectors._auth._signers
import capo_s3vectors._auth._sigv4
from capo_s3vectors._auth._identity import Credentials
from capo_s3vectors._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_s3vectors._auth._zapros_handler import AuthMiddleware
from capo_s3vectors._pagination import resolve_path as _resolve_path
from capo_s3vectors._resources.s3_vectors.vector_bucket_resource import (
    AsyncVectorBucketResource,
)
from capo_s3vectors._services._aws_config import aaws_config
from capo_s3vectors._services._pipeline import (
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
    import capo_s3vectors.types.create_index_input
    import capo_s3vectors.types.create_index_output
    import capo_s3vectors.types.create_vector_bucket_input
    import capo_s3vectors.types.create_vector_bucket_output
    import capo_s3vectors.types.data_type
    import capo_s3vectors.types.delete_index_input
    import capo_s3vectors.types.delete_index_output
    import capo_s3vectors.types.delete_vector_bucket_input
    import capo_s3vectors.types.delete_vector_bucket_output
    import capo_s3vectors.types.delete_vector_bucket_policy_input
    import capo_s3vectors.types.delete_vector_bucket_policy_output
    import capo_s3vectors.types.delete_vectors_input
    import capo_s3vectors.types.delete_vectors_input_list
    import capo_s3vectors.types.delete_vectors_output
    import capo_s3vectors.types.dimension
    import capo_s3vectors.types.distance_metric
    import capo_s3vectors.types.encryption_configuration
    import capo_s3vectors.types.get_index_input
    import capo_s3vectors.types.get_index_output
    import capo_s3vectors.types.get_vector_bucket_input
    import capo_s3vectors.types.get_vector_bucket_logging_input
    import capo_s3vectors.types.get_vector_bucket_logging_output
    import capo_s3vectors.types.get_vector_bucket_output
    import capo_s3vectors.types.get_vector_bucket_policy_input
    import capo_s3vectors.types.get_vector_bucket_policy_output
    import capo_s3vectors.types.get_vectors_input
    import capo_s3vectors.types.get_vectors_input_list
    import capo_s3vectors.types.get_vectors_output
    import capo_s3vectors.types.index_arn
    import capo_s3vectors.types.index_mode
    import capo_s3vectors.types.index_name
    import capo_s3vectors.types.index_summary
    import capo_s3vectors.types.list_indexes_input
    import capo_s3vectors.types.list_indexes_max_results
    import capo_s3vectors.types.list_indexes_next_token
    import capo_s3vectors.types.list_indexes_output
    import capo_s3vectors.types.list_indexes_prefix
    import capo_s3vectors.types.list_output_vector
    import capo_s3vectors.types.list_tags_for_resource_input
    import capo_s3vectors.types.list_tags_for_resource_output
    import capo_s3vectors.types.list_vector_buckets_input
    import capo_s3vectors.types.list_vector_buckets_max_results
    import capo_s3vectors.types.list_vector_buckets_next_token
    import capo_s3vectors.types.list_vector_buckets_output
    import capo_s3vectors.types.list_vector_buckets_prefix
    import capo_s3vectors.types.list_vectors_input
    import capo_s3vectors.types.list_vectors_max_results
    import capo_s3vectors.types.list_vectors_next_token
    import capo_s3vectors.types.list_vectors_output
    import capo_s3vectors.types.list_vectors_segment_count
    import capo_s3vectors.types.list_vectors_segment_index
    import capo_s3vectors.types.metadata_configuration
    import capo_s3vectors.types.metadata_configuration_add
    import capo_s3vectors.types.metadata_configuration_delete
    import capo_s3vectors.types.put_vector_bucket_default_index_mode_input
    import capo_s3vectors.types.put_vector_bucket_default_index_mode_output
    import capo_s3vectors.types.put_vector_bucket_logging_input
    import capo_s3vectors.types.put_vector_bucket_logging_output
    import capo_s3vectors.types.put_vector_bucket_policy_input
    import capo_s3vectors.types.put_vector_bucket_policy_output
    import capo_s3vectors.types.put_vectors_input
    import capo_s3vectors.types.put_vectors_input_list
    import capo_s3vectors.types.put_vectors_output
    import capo_s3vectors.types.query_output_vector
    import capo_s3vectors.types.query_text_list
    import capo_s3vectors.types.query_vectors_input
    import capo_s3vectors.types.query_vectors_next_token
    import capo_s3vectors.types.query_vectors_output
    import capo_s3vectors.types.resource_arn
    import capo_s3vectors.types.tag_key_list
    import capo_s3vectors.types.tag_resource_input
    import capo_s3vectors.types.tag_resource_output
    import capo_s3vectors.types.tags_map
    import capo_s3vectors.types.top_k
    import capo_s3vectors.types.untag_resource_input
    import capo_s3vectors.types.untag_resource_output
    import capo_s3vectors.types.update_index_mode_input
    import capo_s3vectors.types.update_index_mode_output
    import capo_s3vectors.types.update_metadata_configuration_input
    import capo_s3vectors.types.update_metadata_configuration_output
    import capo_s3vectors.types.vector_bucket_arn
    import capo_s3vectors.types.vector_bucket_logging_status
    import capo_s3vectors.types.vector_bucket_name
    import capo_s3vectors.types.vector_bucket_policy
    import capo_s3vectors.types.vector_bucket_summary
    import capo_s3vectors.types.vector_data


class AsyncS3VectorsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncS3VectorsClient:
    """A client for the ``S3Vectors`` service.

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
        self._config = AsyncS3VectorsClientConfig(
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
        self.vector_bucket_resource = AsyncVectorBucketResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncS3VectorsClientConfig = config_overrides or {}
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
        resource_arn: "capo_s3vectors.types.resource_arn.ResourceARN",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
    ) -> "capo_s3vectors.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """<p>Lists all of the tags applied to a specified Amazon S3 Vectors resource. Each tag is a label consisting of a key and value pair. Tags can help you organize, track costs for, and control access to resources. </p> <note> <p>For a list of S3 resources that support tagging, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags">Managing tags for Amazon S3 resources</a>.</p> </note> <dl> <dt>Permissions</dt> <dd> <p>For vector buckets and vector indexes, you must have the <code>s3vectors:ListTagsForResource</code> permission to use this operation.</p> </dd> </dl>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the Amazon S3 Vectors resource that you want to list tags for. The tagged resource can be a vector bucket or a vector index. </p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_s3vectors.types.list_tags_for_resource_input.ListTagsForResourceInput = {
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
        resource_arn: "capo_s3vectors.types.resource_arn.ResourceARN",
        tags: "capo_s3vectors.types.tags_map.TagsMap",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
    ) -> "capo_s3vectors.types.tag_resource_output.TagResourceOutput":
        """<p>Applies one or more user-defined tags to an Amazon S3 Vectors resource or updates existing tags. Each tag is a label consisting of a key and value pair. Tags can help you organize, track costs for, and control access to your resources. You can add up to 50 tags for each resource.</p> <note> <p>For a list of S3 resources that support tagging, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags">Managing tags for Amazon S3 resources</a>.</p> </note> <dl> <dt>Permissions</dt> <dd> <p>For vector buckets and vector indexes, you must have the <code>s3vectors:TagResource</code> permission to use this operation.</p> </dd> </dl>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the Amazon S3 Vectors resource that you're applying tags to. The tagged resource can be a vector bucket or a vector index. </p>
            tags (dict[str, str]): <p>The user-defined tag that you want to add to the specified S3 Vectors resource. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.conflict_exception.ConflictException: <p>The request failed because a vector bucket name or a vector index name already exists. Vector bucket names must be unique within your Amazon Web Services account for each Amazon Web Services Region. Vector index names must be unique within your vector bucket. Choose a different vector bucket name or vector index name, and try again.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.tag_resource

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_s3vectors.types.tag_resource_input.TagResourceInput = {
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
        resource_arn: "capo_s3vectors.types.resource_arn.ResourceARN",
        tag_keys: "capo_s3vectors.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
    ) -> "capo_s3vectors.types.untag_resource_output.UntagResourceOutput":
        """<p>Removes the specified user-defined tags from an Amazon S3 Vectors resource. You can pass one or more tag keys. </p> <note> <p>For a list of S3 resources that support tagging, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#manage-tags">Managing tags for Amazon S3 resources</a>.</p> </note> <dl> <dt>Permissions</dt> <dd> <p>For vector buckets and vector indexes, you must have the <code>s3vectors:UntagResource</code> permission to use this operation.</p> </dd> </dl>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the Amazon S3 Vectors resource that you're removing tags from. The tagged resource can be a vector bucket or a vector index. </p>
            tag_keys (list[str]): <p>The array of tag keys that you're removing from the S3 Vectors resource. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.conflict_exception.ConflictException: <p>The request failed because a vector bucket name or a vector index name already exists. Vector bucket names must be unique within your Amazon Web Services account for each Amazon Web Services Region. Vector index names must be unique within your vector bucket. Choose a different vector bucket name or vector index name, and try again.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.untag_resource

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_s3vectors.types.untag_resource_input.UntagResourceInput = {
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

    async def create_vector_bucket(
        self,
        *,
        vector_bucket_name: "capo_s3vectors.types.vector_bucket_name.VectorBucketName",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        encryption_configuration: Optional[
            "capo_s3vectors.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        tags: Optional["capo_s3vectors.types.tags_map.TagsMap"] = None,
    ) -> "capo_s3vectors.types.create_vector_bucket_output.CreateVectorBucketOutput":
        """<p>Creates a vector bucket in the Amazon Web Services Region that you want your bucket to be in. </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:CreateVectorBucket</code> permission to use this operation. </p> <p>You must have the <code>s3vectors:TagResource</code> permission in addition to <code>s3vectors:CreateVectorBucket</code> permission to create a vector bucket with tags.</p> </dd> </dl>

        Args:
            vector_bucket_name (str): <p>The name of the vector bucket to create. </p>
            encryption_configuration (capo_s3vectors.types.encryption_configuration.EncryptionConfiguration, optional): <p>The encryption configuration for the vector bucket. By default, if you don't specify, all new vectors in Amazon S3 vector buckets use server-side encryption with Amazon S3 managed keys (SSE-S3), specifically <code>AES256</code>. </p>
            tags (dict[str, str], optional): <p>An array of user-defined tags that you would like to apply to the vector bucket that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize and control access to resources. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p> <note> <p>You must have the <code>s3vectors:TagResource</code> permission in addition to <code>s3vectors:CreateVectorBucket</code> permission to create a vector bucket with tags.</p> </note>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.conflict_exception.ConflictException: <p>The request failed because a vector bucket name or a vector index name already exists. Vector bucket names must be unique within your Amazon Web Services account for each Amazon Web Services Region. Vector index names must be unique within your vector bucket. Choose a different vector bucket name or vector index name, and try again.</p>
            capo_s3vectors.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Your request exceeds a service quota. </p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.create_vector_bucket_input.CreateVectorBucketInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.create_vector_bucket_output.CreateVectorBucketOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.create_vector_bucket

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.create_vector_bucket.async_create_vector_bucket(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateVectorBucket")
        )
        input_: capo_s3vectors.types.create_vector_bucket_input.CreateVectorBucketInput = {
            "vector_bucket_name": vector_bucket_name
        }
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_vector_bucket(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
    ) -> "capo_s3vectors.types.delete_vector_bucket_output.DeleteVectorBucketOutput":
        """<p>Deletes a vector bucket. All vector indexes in the vector bucket must be deleted before the vector bucket can be deleted. To perform this operation, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:DeleteVectorBucket</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket to delete.</p>
            vector_bucket_arn (str, optional): <p>The ARN of the vector bucket to delete.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.conflict_exception.ConflictException: <p>The request failed because a vector bucket name or a vector index name already exists. Vector bucket names must be unique within your Amazon Web Services account for each Amazon Web Services Region. Vector index names must be unique within your vector bucket. Choose a different vector bucket name or vector index name, and try again.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.delete_vector_bucket_input.DeleteVectorBucketInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.delete_vector_bucket_output.DeleteVectorBucketOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.delete_vector_bucket

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.delete_vector_bucket.async_delete_vector_bucket(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVectorBucket")
        )
        input_: capo_s3vectors.types.delete_vector_bucket_input.DeleteVectorBucketInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_vector_bucket_policy(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
    ) -> "capo_s3vectors.types.delete_vector_bucket_policy_output.DeleteVectorBucketPolicyOutput":
        """<p>Deletes a vector bucket policy. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:DeleteVectorBucketPolicy</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket to delete the policy from.</p>
            vector_bucket_arn (str, optional): <p>The ARN of the vector bucket to delete the policy from.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.delete_vector_bucket_policy_input.DeleteVectorBucketPolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.delete_vector_bucket_policy_output.DeleteVectorBucketPolicyOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.delete_vector_bucket_policy

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.delete_vector_bucket_policy.async_delete_vector_bucket_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVectorBucketPolicy")
        )
        input_: capo_s3vectors.types.delete_vector_bucket_policy_input.DeleteVectorBucketPolicyInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vector_bucket(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
    ) -> "capo_s3vectors.types.get_vector_bucket_output.GetVectorBucketOutput":
        """<p>Returns vector bucket attributes. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:GetVectorBucket</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket to retrieve information about.</p>
            vector_bucket_arn (str, optional): <p>The ARN of the vector bucket to retrieve information about.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.get_vector_bucket_input.GetVectorBucketInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.get_vector_bucket_output.GetVectorBucketOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.get_vector_bucket

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.get_vector_bucket.async_get_vector_bucket(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVectorBucket")
        )
        input_: capo_s3vectors.types.get_vector_bucket_input.GetVectorBucketInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vector_bucket_logging(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
    ) -> "capo_s3vectors.types.get_vector_bucket_logging_output.GetVectorBucketLoggingOutput":
        """<p>Gets the server access logging configuration for a vector bucket. To specify the bucket, use either the vector bucket name or the vector bucket Amazon Resource Name (ARN). For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html">Server access logging for vector buckets</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:GetVectorBucketLogging</code> permission to use this operation.</p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket. Specify either <code>vectorBucketName</code> or <code>vectorBucketArn</code>.</p>
            vector_bucket_arn (str, optional): <p>The Amazon Resource Name (ARN) of the vector bucket. Specify either <code>vectorBucketName</code> or <code>vectorBucketArn</code>.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.get_vector_bucket_logging_input.GetVectorBucketLoggingInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.get_vector_bucket_logging_output.GetVectorBucketLoggingOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.get_vector_bucket_logging

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.get_vector_bucket_logging.async_get_vector_bucket_logging(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVectorBucketLogging")
        )
        input_: capo_s3vectors.types.get_vector_bucket_logging_input.GetVectorBucketLoggingInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vector_bucket_policy(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
    ) -> "capo_s3vectors.types.get_vector_bucket_policy_output.GetVectorBucketPolicyOutput":
        """<p>Gets details about a vector bucket policy. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:GetVectorBucketPolicy</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket.</p>
            vector_bucket_arn (str, optional): <p>The ARN of the vector bucket.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.get_vector_bucket_policy_input.GetVectorBucketPolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.get_vector_bucket_policy_output.GetVectorBucketPolicyOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.get_vector_bucket_policy

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.get_vector_bucket_policy.async_get_vector_bucket_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVectorBucketPolicy")
        )
        input_: capo_s3vectors.types.get_vector_bucket_policy_input.GetVectorBucketPolicyInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_vector_buckets(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        max_results: Optional[
            "capo_s3vectors.types.list_vector_buckets_max_results.ListVectorBucketsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_s3vectors.types.list_vector_buckets_next_token.ListVectorBucketsNextToken"
        ] = None,
        prefix: Optional[
            "capo_s3vectors.types.list_vector_buckets_prefix.ListVectorBucketsPrefix"
        ] = None,
    ) -> "capo_s3vectors.types.list_vector_buckets_output.ListVectorBucketsOutput":
        """<p>Returns a list of all the vector buckets that are owned by the authenticated sender of the request.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:ListVectorBuckets</code> permission to use this operation. </p> </dd> </dl>

        Args:
            max_results (int, optional): <p>The maximum number of vector buckets to be returned in the response. </p>
            next_token (str, optional): <p>The previous pagination token. </p>
            prefix (str, optional): <p>Limits the response to vector buckets that begin with the specified prefix.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.list_vector_buckets_input.ListVectorBucketsInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.list_vector_buckets_output.ListVectorBucketsOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.list_vector_buckets

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.list_vector_buckets.async_list_vector_buckets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVectorBuckets")
        )
        input_: capo_s3vectors.types.list_vector_buckets_input.ListVectorBucketsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if prefix is not None:
            input_["prefix"] = prefix

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_vector_buckets(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        max_results: Optional[
            "capo_s3vectors.types.list_vector_buckets_max_results.ListVectorBucketsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_s3vectors.types.list_vector_buckets_next_token.ListVectorBucketsNextToken"
        ] = None,
        prefix: Optional[
            "capo_s3vectors.types.list_vector_buckets_prefix.ListVectorBucketsPrefix"
        ] = None,
    ) -> (
        "AsyncIterator[capo_s3vectors.types.vector_bucket_summary.VectorBucketSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_vector_buckets(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                prefix=prefix,
            )
            _page = _resolve_path(_response, ("vector_buckets",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_vector_bucket_default_index_mode(
        self,
        *,
        default_index_mode: "capo_s3vectors.types.index_mode.IndexMode",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
    ) -> "capo_s3vectors.types.put_vector_bucket_default_index_mode_output.PutVectorBucketDefaultIndexModeOutput":
        """<p>Updates the default index mode for a vector bucket. The updated default applies to vector indexes that you create after the request succeeds. The operation doesn't change existing vector indexes. To specify the vector bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:PutVectorBucketDefaultIndexMode</code> permission to use this operation.</p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket to update.</p>
            vector_bucket_arn (str, optional): <p>The Amazon Resource Name (ARN) of the vector bucket to update.</p>
            default_index_mode (capo_s3vectors.types.index_mode.IndexMode): <p>The default mode to assign to new vector indexes in the vector bucket. This change doesn't affect existing vector indexes.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.put_vector_bucket_default_index_mode_input.PutVectorBucketDefaultIndexModeInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.put_vector_bucket_default_index_mode_output.PutVectorBucketDefaultIndexModeOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.put_vector_bucket_default_index_mode

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.put_vector_bucket_default_index_mode.async_put_vector_bucket_default_index_mode(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutVectorBucketDefaultIndexMode")
        )
        input_: capo_s3vectors.types.put_vector_bucket_default_index_mode_input.PutVectorBucketDefaultIndexModeInput = {
            "default_index_mode": default_index_mode
        }
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_vector_bucket_logging(
        self,
        *,
        vector_bucket_logging_status: "capo_s3vectors.types.vector_bucket_logging_status.VectorBucketLoggingStatus",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
    ) -> "capo_s3vectors.types.put_vector_bucket_logging_output.PutVectorBucketLoggingOutput":
        """<p>Sets, updates, or removes the server access logging configuration for a vector bucket. When logging is enabled, Amazon S3 delivers a record of the requests made to the vector bucket and its vector indexes to the target general purpose bucket that you specify. To disable logging, call this operation with an empty <code>vectorBucketLoggingStatus</code>. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html">Server access logging for vector buckets</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> <p>To specify the vector bucket, use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).</p> <p>When you enable or update logging, <code>PutVectorBucketLogging</code> checks that the target bucket is in the same Amazon Web Services Region and owned by the same Amazon Web Services account as the vector bucket, doesn't use SSE-KMS or DSSE-KMS default encryption, and doesn't have S3 Object Lock enabled. If a check fails, the request returns a <code>ValidationException</code> that identifies the failed requirement.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:PutVectorBucketLogging</code> permission to use this operation.</p> <p>To enable or update logging, you also need the <code>s3:ListBucket</code>, <code>s3:GetBucketLocation</code>, <code>s3:GetEncryptionConfiguration</code>, and <code>s3:GetBucketObjectLockConfiguration</code> permissions on the target bucket. S3 Vectors uses your permissions to check the target bucket requirements.</p> <p>To deliver logs, the target bucket must have a bucket policy that grants <code>s3:PutObject</code> to the logging service principal (<code>logging.s3.amazonaws.com</code>). If you enable logging with the Amazon Web Services SDKs, the Amazon Web Services CLI, or the S3 Vectors API, you must add this bucket policy. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html">Server access logging for vector buckets</a> in the <i>Amazon Simple Storage Service User Guide</i>.</p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket. Specify either <code>vectorBucketName</code> or <code>vectorBucketArn</code>.</p>
            vector_bucket_arn (str, optional): <p>The Amazon Resource Name (ARN) of the vector bucket. Specify either <code>vectorBucketName</code> or <code>vectorBucketArn</code>.</p>
            vector_bucket_logging_status (capo_s3vectors.types.vector_bucket_logging_status.VectorBucketLoggingStatus): <p>The logging status to apply to the vector bucket. To disable logging, specify an empty <code>vectorBucketLoggingStatus</code>.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.conflict_exception.ConflictException: <p>The request failed because a vector bucket name or a vector index name already exists. Vector bucket names must be unique within your Amazon Web Services account for each Amazon Web Services Region. Vector index names must be unique within your vector bucket. Choose a different vector bucket name or vector index name, and try again.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.put_vector_bucket_logging_input.PutVectorBucketLoggingInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.put_vector_bucket_logging_output.PutVectorBucketLoggingOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.put_vector_bucket_logging

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.put_vector_bucket_logging.async_put_vector_bucket_logging(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutVectorBucketLogging")
        )
        input_: capo_s3vectors.types.put_vector_bucket_logging_input.PutVectorBucketLoggingInput = {
            "vector_bucket_logging_status": vector_bucket_logging_status
        }
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_vector_bucket_policy(
        self,
        *,
        policy: "capo_s3vectors.types.vector_bucket_policy.VectorBucketPolicy",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
    ) -> "capo_s3vectors.types.put_vector_bucket_policy_output.PutVectorBucketPolicyOutput":
        """<p>Creates a bucket policy for a vector bucket. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:PutVectorBucketPolicy</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket.</p>
            vector_bucket_arn (str, optional): <p>The Amazon Resource Name (ARN) of the vector bucket.</p>
            policy (str): <p>The <code>JSON</code> that defines the policy. For more information about bucket policies for S3 Vectors, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-bucket-policy.html">Managing vector bucket policies</a> in the <i>Amazon S3 User Guide</i>.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.put_vector_bucket_policy_input.PutVectorBucketPolicyInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.put_vector_bucket_policy_output.PutVectorBucketPolicyOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.put_vector_bucket_policy

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.put_vector_bucket_policy.async_put_vector_bucket_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutVectorBucketPolicy")
        )
        input_: capo_s3vectors.types.put_vector_bucket_policy_input.PutVectorBucketPolicyInput = {
            "policy": policy
        }
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_index(
        self,
        *,
        index_name: "capo_s3vectors.types.index_name.IndexName",
        data_type: "capo_s3vectors.types.data_type.DataType",
        dimension: "capo_s3vectors.types.dimension.Dimension",
        distance_metric: "capo_s3vectors.types.distance_metric.DistanceMetric",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
        metadata_configuration: Optional[
            "capo_s3vectors.types.metadata_configuration.MetadataConfiguration"
        ] = None,
        encryption_configuration: Optional[
            "capo_s3vectors.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        tags: Optional["capo_s3vectors.types.tags_map.TagsMap"] = None,
    ) -> "capo_s3vectors.types.create_index_output.CreateIndexOutput":
        """<p>Creates a vector index within a vector bucket. To specify the vector bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN).</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:CreateIndex</code> permission to use this operation.</p> <p>You must have the <code>s3vectors:TagResource</code> permission in addition to <code>s3vectors:CreateIndex</code> permission to create a vector index with tags.</p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket to create the vector index in. </p>
            vector_bucket_arn (str, optional): <p>The Amazon Resource Name (ARN) of the vector bucket to create the vector index in.</p>
            index_name (str): <p>The name of the vector index to create. </p>
            data_type (capo_s3vectors.types.data_type.DataType): <p>The data type of the vectors to be inserted into the vector index. </p>
            dimension (int): <p>The dimensions of the vectors to be inserted into the vector index. </p>
            distance_metric (capo_s3vectors.types.distance_metric.DistanceMetric): <p>The distance metric to be used for similarity search. </p>
            metadata_configuration (capo_s3vectors.types.metadata_configuration.MetadataConfiguration, optional): <p>The metadata configuration for the vector index. </p>
            encryption_configuration (capo_s3vectors.types.encryption_configuration.EncryptionConfiguration, optional): <p>The encryption configuration for a vector index. By default, if you don't specify, all new vectors in the vector index will use the encryption configuration of the vector bucket.</p>
            tags (dict[str, str], optional): <p>An array of user-defined tags that you would like to apply to the vector index that you are creating. A tag is a key-value pair that you apply to your resources. Tags can help you organize, track costs, and control access to resources. For more information, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html">Tagging for cost allocation or attribute-based access control (ABAC)</a>.</p> <note> <p>You must have the <code>s3vectors:TagResource</code> permission in addition to <code>s3vectors:CreateIndex</code> permission to create a vector index with tags.</p> </note>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.conflict_exception.ConflictException: <p>The request failed because a vector bucket name or a vector index name already exists. Vector bucket names must be unique within your Amazon Web Services account for each Amazon Web Services Region. Vector index names must be unique within your vector bucket. Choose a different vector bucket name or vector index name, and try again.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Your request exceeds a service quota. </p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.create_index_input.CreateIndexInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.create_index_output.CreateIndexOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.create_index

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.create_index.async_create_index(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateIndex")
        )
        input_: capo_s3vectors.types.create_index_input.CreateIndexInput = {
            "index_name": index_name,
            "data_type": data_type,
            "dimension": dimension,
            "distance_metric": distance_metric,
        }
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn
        if metadata_configuration is not None:
            input_["metadata_configuration"] = metadata_configuration
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_index(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
    ) -> "capo_s3vectors.types.delete_index_output.DeleteIndexOutput":
        """<p>Deletes a vector index. To specify the vector index, you can either use both the vector bucket name and vector index name, or use the vector index Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:DeleteIndex</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket that contains the vector index. </p>
            index_name (str, optional): <p>The name of the vector index to delete. </p>
            index_arn (str, optional): <p>The ARN of the vector index to delete.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.delete_index_input.DeleteIndexInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.delete_index_output.DeleteIndexOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.delete_index

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.delete_index.async_delete_index(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteIndex")
        )
        input_: capo_s3vectors.types.delete_index_input.DeleteIndexInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if index_name is not None:
            input_["index_name"] = index_name
        if index_arn is not None:
            input_["index_arn"] = index_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_index(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
    ) -> "capo_s3vectors.types.get_index_output.GetIndexOutput":
        """<p>Returns vector index attributes. To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:GetIndex</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket that contains the vector index. </p>
            index_name (str, optional): <p>The name of the vector index.</p>
            index_arn (str, optional): <p>The ARN of the vector index.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.get_index_input.GetIndexInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.get_index_output.GetIndexOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.get_index

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.get_index.async_get_index(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetIndex")
        )
        input_: capo_s3vectors.types.get_index_input.GetIndexInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if index_name is not None:
            input_["index_name"] = index_name
        if index_arn is not None:
            input_["index_arn"] = index_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_indexes(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
        max_results: Optional[
            "capo_s3vectors.types.list_indexes_max_results.ListIndexesMaxResults"
        ] = None,
        next_token: Optional[
            "capo_s3vectors.types.list_indexes_next_token.ListIndexesNextToken"
        ] = None,
        prefix: Optional[
            "capo_s3vectors.types.list_indexes_prefix.ListIndexesPrefix"
        ] = None,
    ) -> "capo_s3vectors.types.list_indexes_output.ListIndexesOutput":
        """<p>Returns a list of all the vector indexes within the specified vector bucket. To specify the bucket, you must use either the vector bucket name or the vector bucket Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:ListIndexes</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket that contains the vector indexes. </p>
            vector_bucket_arn (str, optional): <p>The ARN of the vector bucket that contains the vector indexes.</p>
            max_results (int, optional): <p>The maximum number of items to be returned in the response. </p>
            next_token (str, optional): <p>The previous pagination token. </p>
            prefix (str, optional): <p>Limits the response to vector indexes that begin with the specified prefix.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.list_indexes_input.ListIndexesInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.list_indexes_output.ListIndexesOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.list_indexes

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.list_indexes.async_list_indexes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListIndexes")
        )
        input_: capo_s3vectors.types.list_indexes_input.ListIndexesInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if vector_bucket_arn is not None:
            input_["vector_bucket_arn"] = vector_bucket_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if prefix is not None:
            input_["prefix"] = prefix

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_indexes(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        vector_bucket_arn: Optional[
            "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
        ] = None,
        max_results: Optional[
            "capo_s3vectors.types.list_indexes_max_results.ListIndexesMaxResults"
        ] = None,
        next_token: Optional[
            "capo_s3vectors.types.list_indexes_next_token.ListIndexesNextToken"
        ] = None,
        prefix: Optional[
            "capo_s3vectors.types.list_indexes_prefix.ListIndexesPrefix"
        ] = None,
    ) -> "AsyncIterator[capo_s3vectors.types.index_summary.IndexSummary]":
        _token = next_token
        while True:
            _response = await self.list_indexes(
                config_overrides=config_overrides,
                vector_bucket_name=vector_bucket_name,
                vector_bucket_arn=vector_bucket_arn,
                max_results=max_results,
                next_token=_token,
                prefix=prefix,
            )
            _page = _resolve_path(_response, ("indexes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_index_mode(
        self,
        *,
        index_mode: "capo_s3vectors.types.index_mode.IndexMode",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
    ) -> "capo_s3vectors.types.update_index_mode_output.UpdateIndexModeOutput":
        """<p>Updates the mode for an existing vector index. You can set the mode to <code>ENHANCED</code> for any vector index. You can set the mode to <code>CLASSIC</code> only for a vector index in a vector bucket created before September 30, 2026. This operation doesn't change the default index mode of the vector bucket or the mode of other vector indexes. Specify the vector index by using its Amazon Resource Name (ARN) or both the vector bucket name and vector index name.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:UpdateIndexMode</code> permission to use this operation.</p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket that contains the vector index.</p>
            index_name (str, optional): <p>The name of the vector index to update.</p>
            index_arn (str, optional): <p>The Amazon Resource Name (ARN) of the vector index to update.</p>
            index_mode (capo_s3vectors.types.index_mode.IndexMode): <p>The new mode for the vector index.</p> <p>Valid values:</p> <ul> <li> <p> <code>CLASSIC</code> - Applies metadata filters during the vector search. You can specify <code>CLASSIC</code> only for a vector index in a vector bucket created before September 30, 2026.</p> </li> <li> <p> <code>ENHANCED</code> - Applies metadata filters before the vector search.</p> </li> </ul>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.update_index_mode_input.UpdateIndexModeInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.update_index_mode_output.UpdateIndexModeOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.update_index_mode

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.update_index_mode.async_update_index_mode(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateIndexMode")
        )
        input_: capo_s3vectors.types.update_index_mode_input.UpdateIndexModeInput = {
            "index_mode": index_mode
        }
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if index_name is not None:
            input_["index_name"] = index_name
        if index_arn is not None:
            input_["index_arn"] = index_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_metadata_configuration(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
        add: Optional[
            "capo_s3vectors.types.metadata_configuration_add.MetadataConfigurationAdd"
        ] = None,
        delete: Optional[
            "capo_s3vectors.types.metadata_configuration_delete.MetadataConfigurationDelete"
        ] = None,
    ) -> "capo_s3vectors.types.update_metadata_configuration_output.UpdateMetadataConfigurationOutput":
        """<p>Adds or deletes text search configurations on a vector index. Specify either <code>add</code> or <code>delete</code>, but not both. The vector index must be in <code>ENHANCED</code> mode.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:UpdateMetadataConfiguration</code> permission to use this operation.</p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket that contains the vector index.</p>
            index_name (str, optional): <p>The name of the vector index to update.</p>
            index_arn (str, optional): <p>The Amazon Resource Name (ARN) of the vector index to update.</p>
            add (capo_s3vectors.types.metadata_configuration_add.MetadataConfigurationAdd, optional): <p>Text search configurations to add to the vector index.</p>
            delete (capo_s3vectors.types.metadata_configuration_delete.MetadataConfigurationDelete, optional): <p>Text search configurations to delete from the vector index.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.conflict_exception.ConflictException: <p>The request failed because a vector bucket name or a vector index name already exists. Vector bucket names must be unique within your Amazon Web Services account for each Amazon Web Services Region. Vector index names must be unique within your vector bucket. Choose a different vector bucket name or vector index name, and try again.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.update_metadata_configuration_input.UpdateMetadataConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.update_metadata_configuration_output.UpdateMetadataConfigurationOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.update_metadata_configuration

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.update_metadata_configuration.async_update_metadata_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateMetadataConfiguration")
        )
        input_: capo_s3vectors.types.update_metadata_configuration_input.UpdateMetadataConfigurationInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if index_name is not None:
            input_["index_name"] = index_name
        if index_arn is not None:
            input_["index_arn"] = index_arn
        if add is not None:
            input_["add"] = add
        if delete is not None:
            input_["delete"] = delete

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_vectors(
        self,
        *,
        keys: "capo_s3vectors.types.delete_vectors_input_list.DeleteVectorsInputList",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
    ) -> "capo_s3vectors.types.delete_vectors_output.DeleteVectorsOutput":
        """<p>Deletes one or more vectors in a vector index. To specify the vector index, you can either use both the vector bucket name and vector index name, or use the vector index Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:DeleteVectors</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket that contains the vector index. </p>
            index_name (str, optional): <p>The name of the vector index that contains a vector you want to delete.</p>
            index_arn (str, optional): <p>The ARN of the vector index that contains a vector you want to delete.</p>
            keys (list[str]): <p>The keys of the vectors to delete. </p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.kms_disabled_exception.KmsDisabledException: <p>The specified Amazon Web Services KMS key isn't enabled.</p>
            capo_s3vectors.errors.kms_invalid_key_usage_exception.KmsInvalidKeyUsageException: <p>The request was rejected for one of the following reasons: </p> <ul> <li> <p>The <code>KeyUsage</code> value of the KMS key is incompatible with the API operation.</p> </li> <li> <p>The encryption algorithm or signing algorithm specified for the operation is incompatible with the type of key material in the KMS key (<code>KeySpec</code>).</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors">InvalidKeyUsageException</a> in the <i>Amazon Web Services Key Management Service API Reference</i>.</p>
            capo_s3vectors.errors.kms_invalid_state_exception.KmsInvalidStateException: <p>The key state of the KMS key isn't compatible with the operation.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors">KMSInvalidStateException</a> in the <i>Amazon Web Services Key Management Service API Reference</i>.</p>
            capo_s3vectors.errors.kms_not_found_exception.KmsNotFoundException: <p>The KMS key can't be found.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.delete_vectors_input.DeleteVectorsInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.delete_vectors_output.DeleteVectorsOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.delete_vectors

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.delete_vectors.async_delete_vectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVectors")
        )
        input_: capo_s3vectors.types.delete_vectors_input.DeleteVectorsInput = {
            "keys": keys
        }
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if index_name is not None:
            input_["index_name"] = index_name
        if index_arn is not None:
            input_["index_arn"] = index_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vectors(
        self,
        *,
        keys: "capo_s3vectors.types.get_vectors_input_list.GetVectorsInputList",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
        return_data: Optional[bool] = None,
        return_metadata: Optional[bool] = None,
    ) -> "capo_s3vectors.types.get_vectors_output.GetVectorsOutput":
        """<p>Returns vector attributes. To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:GetVectors</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket that contains the vector index. </p>
            index_name (str, optional): <p>The name of the vector index.</p>
            index_arn (str, optional): <p>The ARN of the vector index.</p>
            keys (list[str]): <p>The names of the vectors you want to return attributes for. </p>
            return_data (bool, optional): <p>Indicates whether to include the vector data in the response. The default value is <code>false</code>.</p>
            return_metadata (bool, optional): <p>Indicates whether to include metadata in the response. The default value is <code>false</code>.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.kms_disabled_exception.KmsDisabledException: <p>The specified Amazon Web Services KMS key isn't enabled.</p>
            capo_s3vectors.errors.kms_invalid_key_usage_exception.KmsInvalidKeyUsageException: <p>The request was rejected for one of the following reasons: </p> <ul> <li> <p>The <code>KeyUsage</code> value of the KMS key is incompatible with the API operation.</p> </li> <li> <p>The encryption algorithm or signing algorithm specified for the operation is incompatible with the type of key material in the KMS key (<code>KeySpec</code>).</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors">InvalidKeyUsageException</a> in the <i>Amazon Web Services Key Management Service API Reference</i>.</p>
            capo_s3vectors.errors.kms_invalid_state_exception.KmsInvalidStateException: <p>The key state of the KMS key isn't compatible with the operation.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors">KMSInvalidStateException</a> in the <i>Amazon Web Services Key Management Service API Reference</i>.</p>
            capo_s3vectors.errors.kms_not_found_exception.KmsNotFoundException: <p>The KMS key can't be found.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.get_vectors_input.GetVectorsInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.get_vectors_output.GetVectorsOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.get_vectors

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.get_vectors.async_get_vectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVectors")
        )
        input_: capo_s3vectors.types.get_vectors_input.GetVectorsInput = {"keys": keys}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if index_name is not None:
            input_["index_name"] = index_name
        if index_arn is not None:
            input_["index_arn"] = index_arn
        if return_data is not None:
            input_["return_data"] = return_data
        if return_metadata is not None:
            input_["return_metadata"] = return_metadata

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_vectors(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
        max_results: Optional[
            "capo_s3vectors.types.list_vectors_max_results.ListVectorsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_s3vectors.types.list_vectors_next_token.ListVectorsNextToken"
        ] = None,
        segment_count: Optional[
            "capo_s3vectors.types.list_vectors_segment_count.ListVectorsSegmentCount"
        ] = None,
        segment_index: Optional[
            "capo_s3vectors.types.list_vectors_segment_index.ListVectorsSegmentIndex"
        ] = None,
        return_data: Optional[bool] = None,
        return_metadata: Optional[bool] = None,
    ) -> "capo_s3vectors.types.list_vectors_output.ListVectorsOutput":
        """<p>List vectors in the specified vector index. To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN). </p> <p> <code>ListVectors</code> operations proceed sequentially; however, for faster performance on a large number of vectors in a vector index, applications can request a parallel <code>ListVectors</code> operation by providing the <code>segmentCount</code> and <code>segmentIndex</code> parameters.</p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:ListVectors</code> permission to use this operation. Additional permissions are required based on the request parameters you specify:</p> <ul> <li> <p>With only <code>s3vectors:ListVectors</code> permission, you can list vector keys when <code>returnData</code> and <code>returnMetadata</code> are both set to false or not specified..</p> </li> <li> <p>If you set <code>returnData</code> or <code>returnMetadata</code> to true, you must have both <code>s3vectors:ListVectors</code> and <code>s3vectors:GetVectors</code> permissions. The request fails with a <code>403 Forbidden</code> error if you request vector data or metadata without the <code>s3vectors:GetVectors</code> permission.</p> </li> </ul> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket. </p>
            index_name (str, optional): <p>The name of the vector index.</p>
            index_arn (str, optional): <p>The Amazon resource Name (ARN) of the vector index.</p>
            max_results (int, optional): <p>The maximum number of vectors to return on a page.</p> <p>If you don't specify <code>maxResults</code>, the <code>ListVectors</code> operation uses a default value of 500.</p> <p>If the processed dataset size exceeds 60 MB before reaching the <code>maxResults</code> value, the operation stops and returns the vectors that are retrieved up to that point, along with a <code>nextToken</code> that you can use in a subsequent request to retrieve the next set of results.</p>
            next_token (str, optional): <p>Pagination token from a previous request. The value of this field is empty for an initial request.</p>
            segment_count (int, optional): <p>For a parallel <code>ListVectors</code> request, <code>segmentCount</code> represents the total number of vector segments into which the <code>ListVectors</code> operation will be divided. The value of <code>segmentCount</code> corresponds to the number of application workers that will perform the parallel <code>ListVectors</code> operation. For example, if you want to use four application threads to list vectors in a vector index, specify a <code>segmentCount</code> value of 4. </p> <p>If you specify a <code>segmentCount</code> value of 1, the <code>ListVectors</code> operation will be sequential rather than parallel.</p> <p>If you specify <code>segmentCount</code>, you must also specify <code>segmentIndex</code>.</p>
            segment_index (int, optional): <p>For a parallel <code>ListVectors</code> request, <code>segmentIndex</code> is the index of the segment from which to list vectors in the current request. It identifies an individual segment to be listed by an application worker. </p> <p>Segment IDs are zero-based, so the first segment is always 0. For example, if you want to use four application threads to list vectors in a vector index, then the first thread specifies a <code>segmentIndex</code> value of 0, the second thread specifies 1, and so on. </p> <p>The value of <code>segmentIndex</code> must be less than the value provided for <code>segmentCount</code>. </p> <p>If you provide <code>segmentIndex</code>, you must also provide <code>segmentCount</code>.</p>
            return_data (bool, optional): <p>If true, the vector data of each vector will be included in the response. The default value is <code>false</code>.</p>
            return_metadata (bool, optional): <p>If true, the metadata associated with each vector will be included in the response. The default value is <code>false</code>.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.list_vectors_input.ListVectorsInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.list_vectors_output.ListVectorsOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.list_vectors

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.list_vectors.async_list_vectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVectors")
        )
        input_: capo_s3vectors.types.list_vectors_input.ListVectorsInput = {}
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if index_name is not None:
            input_["index_name"] = index_name
        if index_arn is not None:
            input_["index_arn"] = index_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if segment_count is not None:
            input_["segment_count"] = segment_count
        if segment_index is not None:
            input_["segment_index"] = segment_index
        if return_data is not None:
            input_["return_data"] = return_data
        if return_metadata is not None:
            input_["return_metadata"] = return_metadata

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_vectors(
        self,
        *,
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
        max_results: Optional[
            "capo_s3vectors.types.list_vectors_max_results.ListVectorsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_s3vectors.types.list_vectors_next_token.ListVectorsNextToken"
        ] = None,
        segment_count: Optional[
            "capo_s3vectors.types.list_vectors_segment_count.ListVectorsSegmentCount"
        ] = None,
        segment_index: Optional[
            "capo_s3vectors.types.list_vectors_segment_index.ListVectorsSegmentIndex"
        ] = None,
        return_data: Optional[bool] = None,
        return_metadata: Optional[bool] = None,
    ) -> "AsyncIterator[capo_s3vectors.types.list_output_vector.ListOutputVector]":
        _token = next_token
        while True:
            _response = await self.list_vectors(
                config_overrides=config_overrides,
                vector_bucket_name=vector_bucket_name,
                index_name=index_name,
                index_arn=index_arn,
                max_results=max_results,
                next_token=_token,
                segment_count=segment_count,
                segment_index=segment_index,
                return_data=return_data,
                return_metadata=return_metadata,
            )
            _page = _resolve_path(_response, ("vectors",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_vectors(
        self,
        *,
        vectors: "capo_s3vectors.types.put_vectors_input_list.PutVectorsInputList",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
    ) -> "capo_s3vectors.types.put_vectors_output.PutVectorsOutput":
        """<p>Adds one or more vectors to a vector index. To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN). </p> <p>For more information about limits, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html">Limitations and restrictions</a> in the <i>Amazon S3 User Guide</i>.</p> <note> <p>When inserting vector data into your vector index, you must provide the vector data as <code>float32</code> (32-bit floating point) values. If you pass higher-precision values to an Amazon Web Services SDK, S3 Vectors converts the values to 32-bit floating point before storing them, and <code>GetVectors</code>, <code>ListVectors</code>, and <code>QueryVectors</code> operations return the float32 values. Different Amazon Web Services SDKs may have different default numeric types, so ensure your vectors are properly formatted as <code>float32</code> values regardless of which SDK you're using. For example, in Python, use <code>numpy.float32</code> or explicitly cast your values.</p> </note> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:PutVectors</code> permission to use this operation. </p> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket that contains the vector index. </p>
            index_name (str, optional): <p>The name of the vector index where you want to write vectors. </p>
            index_arn (str, optional): <p>The ARN of the vector index where you want to write vectors.</p>
            vectors (list[capo_s3vectors.types.put_input_vector.PutInputVector]): <p>The vectors to add to a vector index. The number of vectors in a single request must not exceed the resource capacity, otherwise the request will be rejected with the error <code>ServiceUnavailableException</code> with the error message "Currently unable to handle the request".</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.kms_disabled_exception.KmsDisabledException: <p>The specified Amazon Web Services KMS key isn't enabled.</p>
            capo_s3vectors.errors.kms_invalid_key_usage_exception.KmsInvalidKeyUsageException: <p>The request was rejected for one of the following reasons: </p> <ul> <li> <p>The <code>KeyUsage</code> value of the KMS key is incompatible with the API operation.</p> </li> <li> <p>The encryption algorithm or signing algorithm specified for the operation is incompatible with the type of key material in the KMS key (<code>KeySpec</code>).</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors">InvalidKeyUsageException</a> in the <i>Amazon Web Services Key Management Service API Reference</i>.</p>
            capo_s3vectors.errors.kms_invalid_state_exception.KmsInvalidStateException: <p>The key state of the KMS key isn't compatible with the operation.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors">KMSInvalidStateException</a> in the <i>Amazon Web Services Key Management Service API Reference</i>.</p>
            capo_s3vectors.errors.kms_not_found_exception.KmsNotFoundException: <p>The KMS key can't be found.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Your request exceeds a service quota. </p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.put_vectors_input.PutVectorsInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.put_vectors_output.PutVectorsOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.put_vectors

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.put_vectors.async_put_vectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutVectors")
        )
        input_: capo_s3vectors.types.put_vectors_input.PutVectorsInput = {
            "vectors": vectors
        }
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if index_name is not None:
            input_["index_name"] = index_name
        if index_arn is not None:
            input_["index_arn"] = index_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def query_vectors(
        self,
        *,
        top_k: "capo_s3vectors.types.top_k.TopK",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
        query_vector: Optional["capo_s3vectors.types.vector_data.VectorData"] = None,
        filter: Optional[object] = None,
        query_mode: Optional["capo_s3vectors.types.index_mode.IndexMode"] = None,
        return_metadata: Optional[bool] = None,
        return_distance: Optional[bool] = None,
        query_texts: Optional[
            "capo_s3vectors.types.query_text_list.QueryTextList"
        ] = None,
        return_scores: Optional[bool] = None,
        next_token: Optional[
            "capo_s3vectors.types.query_vectors_next_token.QueryVectorsNextToken"
        ] = None,
    ) -> "capo_s3vectors.types.query_vectors_output.QueryVectorsOutput":
        """<p>Returns matching vector keys from a vector index ranked by vector similarity, full-text relevance, or both. Specify <code>queryVector</code> to perform a vector search, specify <code>queryTexts</code> to perform a full-text search, or specify both to perform a hybrid search. Full-text search ranks results using BM25. Hybrid search combines the vector and full-text rankings using Reciprocal Rank Fusion (RRF).</p> <p>Amazon S3 Vectors ranks results by distance for a vector-only search, by BM25 score for a full-text-only search, and by RRF score for a hybrid search. You can optionally include computed distances, relevance scores, and vector metadata in the response. Full-text and hybrid searches require a vector index in <code>ENHANCED</code> mode.</p> <p>To specify the vector index, you can either use both the vector bucket name and the vector index name, or use the vector index Amazon Resource Name (ARN). </p> <dl> <dt>Permissions</dt> <dd> <p>You must have the <code>s3vectors:QueryVectors</code> permission to use this operation. Additional permissions are required based on the request parameters you specify:</p> <ul> <li> <p>With only <code>s3vectors:QueryVectors</code> permission, you can retrieve vector keys of approximate nearest neighbors and computed distances between these vectors. This permission is sufficient only when you don't set <code>queryTexts</code>, don't set any metadata filters, and don't request metadata (by keeping the <code>returnMetadata</code> parameter set to <code>false</code> or not specified).</p> </li> <li> <p>To use <code>queryTexts</code>, a metadata filter, or <code>returnMetadata</code> set to <code>true</code> with this operation, you must have both the <code>s3vectors:QueryVectors</code> and <code>s3vectors:GetVectors</code> permissions. If you use any of these options without the <code>s3vectors:GetVectors</code> permission, Amazon S3 Vectors returns an <code>AccessDeniedException</code>.</p> </li> </ul> </dd> </dl>

        Args:
            vector_bucket_name (str, optional): <p>The name of the vector bucket that contains the vector index. </p>
            index_name (str, optional): <p>The name of the vector index that you want to query. </p>
            index_arn (str, optional): <p>The ARN of the vector index that you want to query.</p>
            top_k (int): <p>The number of results to return for each query.</p>
            query_vector (capo_s3vectors.types.vector_data.VectorData, optional): <p>The query vector for vector similarity search. The query vector must have the same dimension as the vector index. For example, if the vector index has 384 dimensions, the query vector must also have 384 dimensions. You can omit this parameter when you supply <code>queryTexts</code> to perform a full-text-only search. A request must include <code>queryVector</code>, <code>queryTexts</code>, or both.</p>
            filter (object, optional): <p>Metadata filter to apply during the query. For more information about metadata keys, see <a href="https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html">Metadata filtering</a> in the <i>Amazon S3 User Guide</i>. </p>
            query_mode (capo_s3vectors.types.index_mode.IndexMode, optional): <p>The mode to use to process the query. If you don't specify a query mode, the operation uses the mode that's currently configured for the vector index.</p> <p>Valid values:</p> <ul> <li> <p> <code>CLASSIC</code> - Applies metadata filters during the vector search. You can't specify <code>CLASSIC</code> for an <code>ENHANCED</code> index.</p> </li> <li> <p> <code>ENHANCED</code> - Applies metadata filters before the vector search.</p> </li> </ul>
            return_metadata (bool, optional): <p>Indicates whether to include metadata in the response. The default value is <code>false</code>.</p>
            return_distance (bool, optional): <p>Indicates whether to include the computed distance in the response. The default value is <code>false</code>.</p>
            query_texts (list[capo_s3vectors.types.query_text.QueryText], optional): <p>Full-text queries for searchable metadata keys. Omit <code>queryVector</code> to run a full-text-only search, or provide both fields to run a hybrid search. Each entry must target a distinct searchable metadata key.</p>
            return_scores (bool, optional): <p>Indicates whether to include relevance scores in the response. Full-text-only results can include BM25 scores. Hybrid results can also include a Reciprocal Rank Fusion (RRF) score and vector distance. This setting doesn't add scores to vector-only requests. The default value is <code>false</code>.</p>
            next_token (str, optional): <p>Pagination token from a previous request. The value of this field is empty for an initial request.</p>

        Raises:
            capo_s3vectors.errors.access_denied_exception.AccessDeniedException: <p>Access denied.</p>
            capo_s3vectors.errors.internal_server_exception.InternalServerException: <p>The request failed due to an internal server error.</p>
            capo_s3vectors.errors.request_timeout_exception.RequestTimeoutException: <p>The request timed out. Retry your request.</p>
            capo_s3vectors.errors.too_many_requests_exception.TooManyRequestsException: <p>The request was denied due to request throttling.</p>
            capo_s3vectors.errors.validation_exception.ValidationException: <p>The requested action isn't valid.</p>
            capo_s3vectors.errors.kms_disabled_exception.KmsDisabledException: <p>The specified Amazon Web Services KMS key isn't enabled.</p>
            capo_s3vectors.errors.kms_invalid_key_usage_exception.KmsInvalidKeyUsageException: <p>The request was rejected for one of the following reasons: </p> <ul> <li> <p>The <code>KeyUsage</code> value of the KMS key is incompatible with the API operation.</p> </li> <li> <p>The encryption algorithm or signing algorithm specified for the operation is incompatible with the type of key material in the KMS key (<code>KeySpec</code>).</p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors">InvalidKeyUsageException</a> in the <i>Amazon Web Services Key Management Service API Reference</i>.</p>
            capo_s3vectors.errors.kms_invalid_state_exception.KmsInvalidStateException: <p>The key state of the KMS key isn't compatible with the operation.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/kms/latest/APIReference/API_Encrypt.html#API_Encrypt_Errors">KMSInvalidStateException</a> in the <i>Amazon Web Services Key Management Service API Reference</i>.</p>
            capo_s3vectors.errors.kms_not_found_exception.KmsNotFoundException: <p>The KMS key can't be found.</p>
            capo_s3vectors.errors.not_found_exception.NotFoundException: <p>The request was rejected because the specified resource can't be found.</p>
            capo_s3vectors.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service is unavailable. Wait briefly and retry your request. If it continues to fail, increase your waiting time between retries.</p>
            capo_s3vectors.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_s3vectors.types.query_vectors_input.QueryVectorsInput]",
        ) -> AsyncOperationResponse[
            "capo_s3vectors.types.query_vectors_output.QueryVectorsOutput"
        ]:
            import capo_s3vectors._operations.s3_vectors.query_vectors

            (
                output,
                http_response,
            ) = await capo_s3vectors._operations.s3_vectors.query_vectors.async_query_vectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_s3vectors.types.query_vectors_input.QueryVectorsInput",
        ) -> dict[str, Any]:
            import capo_s3vectors.types.query_vectors_input

            return capo_s3vectors.types.query_vectors_input._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("QueryVectors", redact_input=_redact_input),
        )
        input_: capo_s3vectors.types.query_vectors_input.QueryVectorsInput = {
            "top_k": top_k
        }
        if vector_bucket_name is not None:
            input_["vector_bucket_name"] = vector_bucket_name
        if index_name is not None:
            input_["index_name"] = index_name
        if index_arn is not None:
            input_["index_arn"] = index_arn
        if query_vector is not None:
            input_["query_vector"] = query_vector
        if filter is not None:
            input_["filter"] = filter
        if query_mode is not None:
            input_["query_mode"] = query_mode
        if return_metadata is not None:
            input_["return_metadata"] = return_metadata
        if return_distance is not None:
            input_["return_distance"] = return_distance
        if query_texts is not None:
            input_["query_texts"] = query_texts
        if return_scores is not None:
            input_["return_scores"] = return_scores
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_query_vectors(
        self,
        *,
        top_k: "capo_s3vectors.types.top_k.TopK",
        config_overrides: Optional[AsyncS3VectorsClientConfig] = None,
        vector_bucket_name: Optional[
            "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
        ] = None,
        index_name: Optional["capo_s3vectors.types.index_name.IndexName"] = None,
        index_arn: Optional["capo_s3vectors.types.index_arn.IndexArn"] = None,
        query_vector: Optional["capo_s3vectors.types.vector_data.VectorData"] = None,
        filter: Optional[object] = None,
        query_mode: Optional["capo_s3vectors.types.index_mode.IndexMode"] = None,
        return_metadata: Optional[bool] = None,
        return_distance: Optional[bool] = None,
        query_texts: Optional[
            "capo_s3vectors.types.query_text_list.QueryTextList"
        ] = None,
        return_scores: Optional[bool] = None,
        next_token: Optional[
            "capo_s3vectors.types.query_vectors_next_token.QueryVectorsNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_s3vectors.types.query_output_vector.QueryOutputVector]":
        _token = next_token
        while True:
            _response = await self.query_vectors(
                config_overrides=config_overrides,
                vector_bucket_name=vector_bucket_name,
                index_name=index_name,
                index_arn=index_arn,
                top_k=top_k,
                query_vector=query_vector,
                filter=filter,
                query_mode=query_mode,
                return_metadata=return_metadata,
                return_distance=return_distance,
                query_texts=query_texts,
                return_scores=return_scores,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("vectors",))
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
