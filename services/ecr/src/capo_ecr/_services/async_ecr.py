"""Generated from Smithy shape ``com.amazonaws.ecr#AmazonEC2ContainerRegistry_V20150921``."""

import random
import time
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_ecr._auth._signers
import capo_ecr._auth._sigv4
from capo_ecr._async import anysleep
from capo_ecr._auth._identity import Credentials
from capo_ecr._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_ecr._auth._zapros_handler import AuthMiddleware
from capo_ecr._pagination import resolve_path as _resolve_path
from capo_ecr._services._aws_config import aaws_config
from capo_ecr._services._pipeline import (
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
from capo_ecr._waiters import path_matches
from capo_ecr.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_ecr.types.account_setting_name
    import capo_ecr.types.account_setting_value
    import capo_ecr.types.arn
    import capo_ecr.types.batch_check_layer_availability_request
    import capo_ecr.types.batch_check_layer_availability_response
    import capo_ecr.types.batch_delete_image_request
    import capo_ecr.types.batch_delete_image_response
    import capo_ecr.types.batch_get_image_request
    import capo_ecr.types.batch_get_image_response
    import capo_ecr.types.batch_get_repository_scanning_configuration_request
    import capo_ecr.types.batch_get_repository_scanning_configuration_response
    import capo_ecr.types.batched_operation_layer_digest_list
    import capo_ecr.types.complete_layer_upload_request
    import capo_ecr.types.complete_layer_upload_response
    import capo_ecr.types.create_pull_through_cache_rule_request
    import capo_ecr.types.create_pull_through_cache_rule_response
    import capo_ecr.types.create_repository_creation_template_request
    import capo_ecr.types.create_repository_creation_template_response
    import capo_ecr.types.create_repository_request
    import capo_ecr.types.create_repository_response
    import capo_ecr.types.credential_arn
    import capo_ecr.types.custom_role_arn
    import capo_ecr.types.delete_lifecycle_policy_request
    import capo_ecr.types.delete_lifecycle_policy_response
    import capo_ecr.types.delete_pull_through_cache_rule_request
    import capo_ecr.types.delete_pull_through_cache_rule_response
    import capo_ecr.types.delete_registry_policy_request
    import capo_ecr.types.delete_registry_policy_response
    import capo_ecr.types.delete_repository_creation_template_request
    import capo_ecr.types.delete_repository_creation_template_response
    import capo_ecr.types.delete_repository_policy_request
    import capo_ecr.types.delete_repository_policy_response
    import capo_ecr.types.delete_repository_request
    import capo_ecr.types.delete_repository_response
    import capo_ecr.types.delete_signing_configuration_request
    import capo_ecr.types.delete_signing_configuration_response
    import capo_ecr.types.deregister_pull_time_update_exclusion_request
    import capo_ecr.types.deregister_pull_time_update_exclusion_response
    import capo_ecr.types.describe_image_replication_status_request
    import capo_ecr.types.describe_image_replication_status_response
    import capo_ecr.types.describe_image_scan_findings_request
    import capo_ecr.types.describe_image_scan_findings_response
    import capo_ecr.types.describe_image_signing_status_request
    import capo_ecr.types.describe_image_signing_status_response
    import capo_ecr.types.describe_images_filter
    import capo_ecr.types.describe_images_request
    import capo_ecr.types.describe_images_response
    import capo_ecr.types.describe_pull_through_cache_rules_request
    import capo_ecr.types.describe_pull_through_cache_rules_response
    import capo_ecr.types.describe_registry_request
    import capo_ecr.types.describe_registry_response
    import capo_ecr.types.describe_replication_backfill_results_request
    import capo_ecr.types.describe_replication_backfill_results_response
    import capo_ecr.types.describe_repositories_request
    import capo_ecr.types.describe_repositories_response
    import capo_ecr.types.describe_repository_creation_templates_request
    import capo_ecr.types.describe_repository_creation_templates_response
    import capo_ecr.types.encryption_configuration
    import capo_ecr.types.encryption_configuration_for_repository_creation_template
    import capo_ecr.types.fifty_max_results
    import capo_ecr.types.force_flag
    import capo_ecr.types.get_account_setting_request
    import capo_ecr.types.get_account_setting_response
    import capo_ecr.types.get_authorization_token_registry_id_list
    import capo_ecr.types.get_authorization_token_request
    import capo_ecr.types.get_authorization_token_response
    import capo_ecr.types.get_download_url_for_layer_request
    import capo_ecr.types.get_download_url_for_layer_response
    import capo_ecr.types.get_lifecycle_policy_preview_request
    import capo_ecr.types.get_lifecycle_policy_preview_response
    import capo_ecr.types.get_lifecycle_policy_request
    import capo_ecr.types.get_lifecycle_policy_response
    import capo_ecr.types.get_registry_policy_request
    import capo_ecr.types.get_registry_policy_response
    import capo_ecr.types.get_registry_scanning_configuration_request
    import capo_ecr.types.get_registry_scanning_configuration_response
    import capo_ecr.types.get_repository_policy_request
    import capo_ecr.types.get_repository_policy_response
    import capo_ecr.types.get_signing_configuration_request
    import capo_ecr.types.get_signing_configuration_response
    import capo_ecr.types.image_detail
    import capo_ecr.types.image_digest
    import capo_ecr.types.image_identifier
    import capo_ecr.types.image_identifier_list
    import capo_ecr.types.image_manifest
    import capo_ecr.types.image_scanning_configuration
    import capo_ecr.types.image_tag
    import capo_ecr.types.image_tag_mutability
    import capo_ecr.types.image_tag_mutability_exclusion_filters
    import capo_ecr.types.initiate_layer_upload_request
    import capo_ecr.types.initiate_layer_upload_response
    import capo_ecr.types.layer_digest
    import capo_ecr.types.layer_digest_list
    import capo_ecr.types.layer_part_blob
    import capo_ecr.types.lifecycle_policy_preview_filter
    import capo_ecr.types.lifecycle_policy_preview_result
    import capo_ecr.types.lifecycle_policy_text
    import capo_ecr.types.lifecycle_policy_text_for_repository_creation_template
    import capo_ecr.types.lifecycle_preview_max_results
    import capo_ecr.types.list_image_referrers_filter
    import capo_ecr.types.list_image_referrers_request
    import capo_ecr.types.list_image_referrers_response
    import capo_ecr.types.list_images_filter
    import capo_ecr.types.list_images_request
    import capo_ecr.types.list_images_response
    import capo_ecr.types.list_pull_time_update_exclusions_request
    import capo_ecr.types.list_pull_time_update_exclusions_response
    import capo_ecr.types.list_replication_backfills_request
    import capo_ecr.types.list_replication_backfills_response
    import capo_ecr.types.list_tags_for_resource_request
    import capo_ecr.types.list_tags_for_resource_response
    import capo_ecr.types.max_results
    import capo_ecr.types.media_type
    import capo_ecr.types.media_type_list
    import capo_ecr.types.next_token
    import capo_ecr.types.part_size
    import capo_ecr.types.prefix
    import capo_ecr.types.prefix_list
    import capo_ecr.types.principal_arn
    import capo_ecr.types.pull_through_cache_rule
    import capo_ecr.types.pull_through_cache_rule_repository_prefix
    import capo_ecr.types.pull_through_cache_rule_repository_prefix_list
    import capo_ecr.types.put_account_setting_request
    import capo_ecr.types.put_account_setting_response
    import capo_ecr.types.put_image_request
    import capo_ecr.types.put_image_response
    import capo_ecr.types.put_image_scanning_configuration_request
    import capo_ecr.types.put_image_scanning_configuration_response
    import capo_ecr.types.put_image_tag_mutability_request
    import capo_ecr.types.put_image_tag_mutability_response
    import capo_ecr.types.put_lifecycle_policy_request
    import capo_ecr.types.put_lifecycle_policy_response
    import capo_ecr.types.put_registry_policy_request
    import capo_ecr.types.put_registry_policy_response
    import capo_ecr.types.put_registry_scanning_configuration_request
    import capo_ecr.types.put_registry_scanning_configuration_response
    import capo_ecr.types.put_replication_configuration_request
    import capo_ecr.types.put_replication_configuration_response
    import capo_ecr.types.put_signing_configuration_request
    import capo_ecr.types.put_signing_configuration_response
    import capo_ecr.types.rct_applied_for_list
    import capo_ecr.types.register_pull_time_update_exclusion_request
    import capo_ecr.types.register_pull_time_update_exclusion_response
    import capo_ecr.types.registry_id
    import capo_ecr.types.registry_policy_text
    import capo_ecr.types.registry_scanning_rule_list
    import capo_ecr.types.replication_backfill_id
    import capo_ecr.types.replication_backfill_result
    import capo_ecr.types.replication_backfill_result_status
    import capo_ecr.types.replication_backfill_summary
    import capo_ecr.types.replication_configuration
    import capo_ecr.types.replication_destination
    import capo_ecr.types.repository
    import capo_ecr.types.repository_creation_template
    import capo_ecr.types.repository_name
    import capo_ecr.types.repository_name_list
    import capo_ecr.types.repository_policy_text
    import capo_ecr.types.repository_template_description
    import capo_ecr.types.scan_type
    import capo_ecr.types.scanning_configuration_repository_name_list
    import capo_ecr.types.set_repository_policy_request
    import capo_ecr.types.set_repository_policy_response
    import capo_ecr.types.signing_configuration
    import capo_ecr.types.start_image_scan_request
    import capo_ecr.types.start_image_scan_response
    import capo_ecr.types.start_lifecycle_policy_preview_request
    import capo_ecr.types.start_lifecycle_policy_preview_response
    import capo_ecr.types.start_replication_backfill_request
    import capo_ecr.types.start_replication_backfill_response
    import capo_ecr.types.stop_replication_backfill_request
    import capo_ecr.types.stop_replication_backfill_response
    import capo_ecr.types.subject_identifier
    import capo_ecr.types.tag_key_list
    import capo_ecr.types.tag_list
    import capo_ecr.types.tag_resource_request
    import capo_ecr.types.tag_resource_response
    import capo_ecr.types.target_storage_class
    import capo_ecr.types.untag_resource_request
    import capo_ecr.types.untag_resource_response
    import capo_ecr.types.update_image_storage_class_request
    import capo_ecr.types.update_image_storage_class_response
    import capo_ecr.types.update_pull_through_cache_rule_request
    import capo_ecr.types.update_pull_through_cache_rule_response
    import capo_ecr.types.update_repository_creation_template_request
    import capo_ecr.types.update_repository_creation_template_response
    import capo_ecr.types.upload_id
    import capo_ecr.types.upload_layer_part_request
    import capo_ecr.types.upload_layer_part_response
    import capo_ecr.types.upstream_registry
    import capo_ecr.types.url
    import capo_ecr.types.validate_pull_through_cache_rule_request
    import capo_ecr.types.validate_pull_through_cache_rule_response


class AsyncECRClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncECRClient:
    """A client for the ``ECR`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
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
        use_dual_stack: bool | None = None,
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
        self._config = AsyncECRClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncECRClientConfig = config_overrides or {}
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
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def batch_check_layer_availability(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        layer_digests: "capo_ecr.types.batched_operation_layer_digest_list.BatchedOperationLayerDigestList",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.batch_check_layer_availability_response.BatchCheckLayerAvailabilityResponse":
        """<p>Checks the availability of one or more image layers in a repository.</p> <p>When an image is pushed to a repository, each image layer is checked to verify if it has been uploaded before. If it has been uploaded, then the image layer is skipped.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the image layers to check. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository that is associated with the image layers to check.</p>
            layer_digests (list[str]): <p>The digests of the image layers to check.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.batch_check_layer_availability_request.BatchCheckLayerAvailabilityRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.batch_check_layer_availability_response.BatchCheckLayerAvailabilityResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.batch_check_layer_availability

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.batch_check_layer_availability.async_batch_check_layer_availability(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchCheckLayerAvailability")
        )
        input_: capo_ecr.types.batch_check_layer_availability_request.BatchCheckLayerAvailabilityRequest = {
            "repository_name": repository_name,
            "layer_digests": layer_digests,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_delete_image(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_ids: "capo_ecr.types.image_identifier_list.ImageIdentifierList",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.batch_delete_image_response.BatchDeleteImageResponse":
        """<p>Deletes a list of specified images within a repository. Images are specified with either an <code>imageTag</code> or <code>imageDigest</code>.</p> <p>You can remove a tag from an image by specifying the image's tag in your request. When you remove the last tag from an image, the image is deleted from your repository.</p> <p>You can completely delete an image (and all of its tags) by specifying the image's digest in your request.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the image to delete. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The repository that contains the image to delete.</p>
            image_ids (list[capo_ecr.types.image_identifier.ImageIdentifier]): <p>A list of image ID references that correspond to images to delete. The format of the <code>imageIds</code> reference is <code>imageTag=tag</code> or <code>imageDigest=digest</code>.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete multiple images
            This example deletes images with the tags precise and trusty in a repository called ubuntu in the default registry for an account.

            >>> await client.batch_delete_image(repository_name='ubuntu', image_ids=[{'imageTag': 'precise'}, {'imageTag': 'trusty'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.batch_delete_image_request.BatchDeleteImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.batch_delete_image_response.BatchDeleteImageResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.batch_delete_image

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.batch_delete_image.async_batch_delete_image(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchDeleteImage")
        )
        input_: capo_ecr.types.batch_delete_image_request.BatchDeleteImageRequest = {
            "repository_name": repository_name,
            "image_ids": image_ids,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_image(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_ids: "capo_ecr.types.image_identifier_list.ImageIdentifierList",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        accepted_media_types: Optional[
            "capo_ecr.types.media_type_list.MediaTypeList"
        ] = None,
    ) -> "capo_ecr.types.batch_get_image_response.BatchGetImageResponse":
        """<p>Gets detailed information for an image. Images are specified with either an <code>imageTag</code> or <code>imageDigest</code>.</p> <p>When an image is pulled, the BatchGetImage API is called once to retrieve the image manifest.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the images to describe. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The repository that contains the images to describe.</p>
            image_ids (list[capo_ecr.types.image_identifier.ImageIdentifier]): <p>A list of image ID references that correspond to images to describe. The format of the <code>imageIds</code> reference is <code>imageTag=tag</code> or <code>imageDigest=digest</code>.</p>
            accepted_media_types (list[str], optional): <p>The accepted media types for the request.</p> <p>Valid values: <code>application/vnd.docker.distribution.manifest.v1+json</code> | <code>application/vnd.docker.distribution.manifest.v2+json</code> | <code>application/vnd.oci.image.manifest.v1+json</code> </p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.unable_to_get_upstream_image_exception.UnableToGetUpstreamImageException: <p>The image or images were unable to be pulled using the pull through cache rule. This is usually caused because of an issue with the Secrets Manager secret containing the credentials for the upstream registry.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To obtain multiple images in a single request
            This example obtains information for an image with a specified image digest ID from the repository named ubuntu in the current account.

            >>> await client.batch_get_image(repository_name='ubuntu', image_ids=[{'imageTag': 'precise'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.batch_get_image_request.BatchGetImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.batch_get_image_response.BatchGetImageResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.batch_get_image

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.batch_get_image.async_batch_get_image(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetImage")
        )
        input_: capo_ecr.types.batch_get_image_request.BatchGetImageRequest = {
            "repository_name": repository_name,
            "image_ids": image_ids,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if accepted_media_types is not None:
            input_["accepted_media_types"] = accepted_media_types

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_repository_scanning_configuration(
        self,
        repository_names: "capo_ecr.types.scanning_configuration_repository_name_list.ScanningConfigurationRepositoryNameList",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.batch_get_repository_scanning_configuration_response.BatchGetRepositoryScanningConfigurationResponse":
        """<p>Gets the scanning configuration for one or more repositories.</p>

        Args:
            repository_names (list[str]): <p>One or more repository names to get the scanning configuration for.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.batch_get_repository_scanning_configuration_request.BatchGetRepositoryScanningConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.batch_get_repository_scanning_configuration_response.BatchGetRepositoryScanningConfigurationResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.batch_get_repository_scanning_configuration

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.batch_get_repository_scanning_configuration.async_batch_get_repository_scanning_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetRepositoryScanningConfiguration"),
        )
        input_: capo_ecr.types.batch_get_repository_scanning_configuration_request.BatchGetRepositoryScanningConfigurationRequest = {
            "repository_names": repository_names
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def complete_layer_upload(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        upload_id: "capo_ecr.types.upload_id.UploadId",
        layer_digests: "capo_ecr.types.layer_digest_list.LayerDigestList",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.complete_layer_upload_response.CompleteLayerUploadResponse":
        """<p>Informs Amazon ECR that the image layer upload has completed for a specified registry, repository name, and upload ID. You can optionally provide a <code>sha256</code> digest of the image layer for data validation purposes.</p> <p>When an image is pushed, the CompleteLayerUpload API is called once per each new image layer to verify that the upload has completed.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry to which to upload layers. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository to associate with the image layer.</p>
            upload_id (str): <p>The upload ID from a previous <a>InitiateLayerUpload</a> operation to associate with the image layer.</p>
            layer_digests (list[str]): <p>The <code>sha256</code> digest of the image layer.</p>

        Raises:
            capo_ecr.errors.empty_upload_exception.EmptyUploadException: <p>The specified layer upload does not contain any layer parts.</p>
            capo_ecr.errors.invalid_layer_exception.InvalidLayerException: <p>The layer digest calculation performed by Amazon ECR upon receipt of the image layer does not match the digest specified.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.kms_exception.KmsException: <p>The operation failed due to a KMS exception.</p>
            capo_ecr.errors.layer_already_exists_exception.LayerAlreadyExistsException: <p>The image layer already exists in the associated repository.</p>
            capo_ecr.errors.layer_part_too_small_exception.LayerPartTooSmallException: <p>Layer parts must be at least 5 MiB in size.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.upload_not_found_exception.UploadNotFoundException: <p>The upload could not be found, or the specified upload ID is not valid for this repository.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.complete_layer_upload_request.CompleteLayerUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.complete_layer_upload_response.CompleteLayerUploadResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.complete_layer_upload

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.complete_layer_upload.async_complete_layer_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CompleteLayerUpload")
        )
        input_: capo_ecr.types.complete_layer_upload_request.CompleteLayerUploadRequest = {
            "repository_name": repository_name,
            "upload_id": upload_id,
            "layer_digests": layer_digests,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_pull_through_cache_rule(
        self,
        ecr_repository_prefix: "capo_ecr.types.pull_through_cache_rule_repository_prefix.PullThroughCacheRuleRepositoryPrefix",
        *,
        upstream_registry_url: "capo_ecr.types.url.Url",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        upstream_registry: Optional[
            "capo_ecr.types.upstream_registry.UpstreamRegistry"
        ] = None,
        credential_arn: Optional["capo_ecr.types.credential_arn.CredentialArn"] = None,
        custom_role_arn: Optional[
            "capo_ecr.types.custom_role_arn.CustomRoleArn"
        ] = None,
        upstream_role_arn: Optional[
            "capo_ecr.types.custom_role_arn.CustomRoleArn"
        ] = None,
        upstream_repository_prefix: Optional[
            "capo_ecr.types.pull_through_cache_rule_repository_prefix.PullThroughCacheRuleRepositoryPrefix"
        ] = None,
    ) -> "capo_ecr.types.create_pull_through_cache_rule_response.CreatePullThroughCacheRuleResponse":
        """<p>Creates a pull through cache rule. A pull through cache rule provides a way to cache images from an upstream registry source in your Amazon ECR private registry. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html">Using pull through cache rules</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Args:
            ecr_repository_prefix (str): <p>The repository name prefix to use when caching images from the source registry.</p> <important> <p>There is always an assumed <code>/</code> applied to the end of the prefix. If you specify <code>ecr-public</code> as the prefix, Amazon ECR treats that as <code>ecr-public/</code>.</p> </important>
            upstream_registry_url (str): <p>The registry URL of the upstream public registry to use as the source for the pull through cache rule. The following is the syntax to use for each supported upstream registry.</p> <ul> <li> <p>Amazon ECR (<code>ecr</code>) – <code><accountId>.dkr.ecr.<region>.amazonaws.com</code> </p> </li> <li> <p>Amazon ECR Public (<code>ecr-public</code>) – <code>public.ecr.aws</code> </p> </li> <li> <p>Amazon ECR Public Premium (<code>ecr-public-premium</code>) – <code>ecr-premium.aws.com</code>, the registry endpoint for Amazon ECR Public Premium images</p> </li> <li> <p>Docker Hub (<code>docker-hub</code>) – <code>registry-1.docker.io</code> </p> </li> <li> <p>GitHub Container Registry (<code>github-container-registry</code>) – <code>ghcr.io</code> </p> </li> <li> <p>GitLab Container Registry (<code>gitlab-container-registry</code>) – <code>registry.gitlab.com</code> </p> </li> <li> <p>Kubernetes (<code>k8s</code>) – <code>registry.k8s.io</code> </p> </li> <li> <p>Microsoft Azure Container Registry (<code>azure-container-registry</code>) – <code><custom>.azurecr.io</code> </p> </li> <li> <p>Quay (<code>quay</code>) – <code>quay.io</code> </p> </li> </ul>
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry to create the pull through cache rule for. If you do not specify a registry, the default registry is assumed.</p>
            upstream_registry (capo_ecr.types.upstream_registry.UpstreamRegistry, optional): <p>The name of the upstream registry.</p>
            credential_arn (str, optional): <p>The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that identifies the credentials to authenticate to the upstream registry. You can't use this parameter with the Amazon ECR Public Premium upstream registry.</p>
            custom_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role that Amazon ECR assumes to authenticate to the upstream registry. This role must be in the same account as the registry that you are configuring.</p> <p>For an Amazon ECR Public Premium upstream registry, specify this role together with <code>upstreamRoleArn</code>. If you specify neither role, Amazon ECR uses its service-linked role.</p>
            upstream_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role in the <code>aws</code> partition that Amazon ECR assumes through <code>customRoleArn</code> to authenticate to the Amazon ECR Public Premium upstream registry. You can use this parameter only for the Amazon ECR Public Premium upstream registry, and it requires <code>customRoleArn</code>.</p>
            upstream_repository_prefix (str, optional): <p>The repository name prefix of the upstream registry to match with the upstream repository name. When this field isn't specified, Amazon ECR will use the <code>ROOT</code>.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.pull_through_cache_rule_already_exists_exception.PullThroughCacheRuleAlreadyExistsException: <p>A pull through cache rule with these settings already exists for the private registry.</p>
            capo_ecr.errors.secret_not_found_exception.SecretNotFoundException: <p>The ARN of the secret specified in the pull through cache rule was not found. Update the pull through cache rule with a valid secret ARN and try again.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.unable_to_access_secret_exception.UnableToAccessSecretException: <p>The secret is unable to be accessed. Verify the resource permissions for the secret and try again.</p>
            capo_ecr.errors.unable_to_decrypt_secret_value_exception.UnableToDecryptSecretValueException: <p>The secret is accessible but is unable to be decrypted. Verify the resource permisisons and try again.</p>
            capo_ecr.errors.unsupported_upstream_registry_exception.UnsupportedUpstreamRegistryException: <p>The specified upstream registry isn't supported.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.create_pull_through_cache_rule_request.CreatePullThroughCacheRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.create_pull_through_cache_rule_response.CreatePullThroughCacheRuleResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.create_pull_through_cache_rule

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.create_pull_through_cache_rule.async_create_pull_through_cache_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePullThroughCacheRule")
        )
        input_: capo_ecr.types.create_pull_through_cache_rule_request.CreatePullThroughCacheRuleRequest = {
            "ecr_repository_prefix": ecr_repository_prefix,
            "upstream_registry_url": upstream_registry_url,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if upstream_registry is not None:
            input_["upstream_registry"] = upstream_registry
        if credential_arn is not None:
            input_["credential_arn"] = credential_arn
        if custom_role_arn is not None:
            input_["custom_role_arn"] = custom_role_arn
        if upstream_role_arn is not None:
            input_["upstream_role_arn"] = upstream_role_arn
        if upstream_repository_prefix is not None:
            input_["upstream_repository_prefix"] = upstream_repository_prefix

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_repository(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        tags: Optional["capo_ecr.types.tag_list.TagList"] = None,
        image_tag_mutability: Optional[
            "capo_ecr.types.image_tag_mutability.ImageTagMutability"
        ] = None,
        image_tag_mutability_exclusion_filters: Optional[
            "capo_ecr.types.image_tag_mutability_exclusion_filters.ImageTagMutabilityExclusionFilters"
        ] = None,
        image_scanning_configuration: Optional[
            "capo_ecr.types.image_scanning_configuration.ImageScanningConfiguration"
        ] = None,
        encryption_configuration: Optional[
            "capo_ecr.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
    ) -> "capo_ecr.types.create_repository_response.CreateRepositoryResponse":
        """<p>Creates a repository. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/Repositories.html">Amazon ECR repositories</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry to create the repository. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name to use for the repository. The repository name may be specified on its own (such as <code>nginx-web-app</code>) or it can be prepended with a namespace to group the repository into a category (such as <code>project-a/nginx-web-app</code>).</p> <p>The repository name must start with a letter and can only contain lowercase letters, numbers, hyphens, underscores, and forward slashes.</p>
            tags (list[capo_ecr.types.tag.Tag], optional): <p>The metadata that you apply to the repository to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            image_tag_mutability (capo_ecr.types.image_tag_mutability.ImageTagMutability, optional): <p>The tag mutability setting for the repository. If this parameter is omitted, the default setting of <code>MUTABLE</code> will be used which will allow image tags to be overwritten. If <code>IMMUTABLE</code> is specified, all image tags within the repository will be immutable which will prevent them from being overwritten.</p>
            image_tag_mutability_exclusion_filters (list[capo_ecr.types.image_tag_mutability_exclusion_filter.ImageTagMutabilityExclusionFilter], optional): <p>A list of filters that specify which image tags should be excluded from the repository's image tag mutability setting.</p>
            image_scanning_configuration (capo_ecr.types.image_scanning_configuration.ImageScanningConfiguration, optional): <important> <p>The <code>imageScanningConfiguration</code> parameter is being deprecated, in favor of specifying the image scanning configuration at the registry level. For more information, see <code>PutRegistryScanningConfiguration</code>.</p> </important> <p>The image scanning configuration for the repository. This determines whether images are scanned for known vulnerabilities after being pushed to the repository.</p>
            encryption_configuration (capo_ecr.types.encryption_configuration.EncryptionConfiguration, optional): <p>The encryption configuration for the repository. This determines how the contents of your repository are encrypted at rest.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.invalid_tag_parameter_exception.InvalidTagParameterException: <p>An invalid parameter has been specified. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            capo_ecr.errors.kms_exception.KmsException: <p>The operation failed due to a KMS exception.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.repository_already_exists_exception.RepositoryAlreadyExistsException: <p>The specified repository already exists in the specified registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.too_many_tags_exception.TooManyTagsException: <p>The list of tags on the repository is over the limit. The maximum number of tags that can be applied to a repository is 50.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To create a new repository
            This example creates a repository called nginx-web-app inside the project-a namespace in the default registry for an account.

            >>> await client.create_repository(repository_name='project-a/nginx-web-app')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.create_repository_request.CreateRepositoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.create_repository_response.CreateRepositoryResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.create_repository

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.create_repository.async_create_repository(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateRepository")
        )
        input_: capo_ecr.types.create_repository_request.CreateRepositoryRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if tags is not None:
            input_["tags"] = tags
        if image_tag_mutability is not None:
            input_["image_tag_mutability"] = image_tag_mutability
        if image_tag_mutability_exclusion_filters is not None:
            input_["image_tag_mutability_exclusion_filters"] = (
                image_tag_mutability_exclusion_filters
            )
        if image_scanning_configuration is not None:
            input_["image_scanning_configuration"] = image_scanning_configuration
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_repository_creation_template(
        self,
        prefix: "capo_ecr.types.prefix.Prefix",
        *,
        applied_for: "capo_ecr.types.rct_applied_for_list.RCTAppliedForList",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        description: Optional[
            "capo_ecr.types.repository_template_description.RepositoryTemplateDescription"
        ] = None,
        encryption_configuration: Optional[
            "capo_ecr.types.encryption_configuration_for_repository_creation_template.EncryptionConfigurationForRepositoryCreationTemplate"
        ] = None,
        resource_tags: Optional["capo_ecr.types.tag_list.TagList"] = None,
        image_tag_mutability: Optional[
            "capo_ecr.types.image_tag_mutability.ImageTagMutability"
        ] = None,
        image_tag_mutability_exclusion_filters: Optional[
            "capo_ecr.types.image_tag_mutability_exclusion_filters.ImageTagMutabilityExclusionFilters"
        ] = None,
        repository_policy: Optional[
            "capo_ecr.types.repository_policy_text.RepositoryPolicyText"
        ] = None,
        lifecycle_policy: Optional[
            "capo_ecr.types.lifecycle_policy_text_for_repository_creation_template.LifecyclePolicyTextForRepositoryCreationTemplate"
        ] = None,
        custom_role_arn: Optional[
            "capo_ecr.types.custom_role_arn.CustomRoleArn"
        ] = None,
    ) -> "capo_ecr.types.create_repository_creation_template_response.CreateRepositoryCreationTemplateResponse":
        """<p>Creates a repository creation template. This template is used to define the settings for repositories created by Amazon ECR on your behalf. For example, repositories created through pull through cache actions. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-creation-templates.html">Private repository creation templates</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Args:
            prefix (str): <p>The repository namespace prefix to associate with the template. All repositories created using this namespace prefix will have the settings defined in this template applied. For example, a prefix of <code>prod</code> would apply to all repositories beginning with <code>prod/</code>. Similarly, a prefix of <code>prod/team</code> would apply to all repositories beginning with <code>prod/team/</code>.</p> <p>To apply a template to all repositories in your registry that don't have an associated creation template, you can use <code>ROOT</code> as the prefix.</p> <important> <p>There is always an assumed <code>/</code> applied to the end of the prefix. If you specify <code>ecr-public</code> as the prefix, Amazon ECR treats that as <code>ecr-public/</code>. When using a pull through cache rule, the repository prefix you specify during rule creation is what you should specify as your repository creation template prefix as well.</p> </important>
            description (str, optional): <p>A description for the repository creation template.</p>
            encryption_configuration (capo_ecr.types.encryption_configuration_for_repository_creation_template.EncryptionConfigurationForRepositoryCreationTemplate, optional): <p>The encryption configuration to use for repositories created using the template.</p>
            resource_tags (list[capo_ecr.types.tag.Tag], optional): <p>The metadata to apply to the repository to help you categorize and organize. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            image_tag_mutability (capo_ecr.types.image_tag_mutability.ImageTagMutability, optional): <p>The tag mutability setting for the repository. If this parameter is omitted, the default setting of <code>MUTABLE</code> will be used which will allow image tags to be overwritten. If <code>IMMUTABLE</code> is specified, all image tags within the repository will be immutable which will prevent them from being overwritten.</p>
            image_tag_mutability_exclusion_filters (list[capo_ecr.types.image_tag_mutability_exclusion_filter.ImageTagMutabilityExclusionFilter], optional): <p>A list of filters that specify which image tags should be excluded from the repository creation template's image tag mutability setting.</p>
            repository_policy (str, optional): <p>The repository policy to apply to repositories created using the template. A repository policy is a permissions policy associated with a repository to control access permissions. </p>
            lifecycle_policy (str, optional): <p>The lifecycle policy to use for repositories created using the template.</p>
            applied_for (list[capo_ecr.types.rct_applied_for.RCTAppliedFor]): <p>A list of enumerable strings representing the Amazon ECR repository creation scenarios that this template will apply towards. The supported scenarios are <code>PULL_THROUGH_CACHE</code>, <code>REPLICATION</code>, and <code>CREATE_ON_PUSH</code> </p>
            custom_role_arn (str, optional): <p>The ARN of the role to be assumed by Amazon ECR. This role must be in the same account as the registry that you are configuring. Amazon ECR will assume your supplied role when the customRoleArn is specified. When this field isn't specified, Amazon ECR will use the service-linked role for the repository creation template.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.template_already_exists_exception.TemplateAlreadyExistsException: <p>The repository creation template already exists. Specify a unique prefix and try again.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.create_repository_creation_template_request.CreateRepositoryCreationTemplateRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.create_repository_creation_template_response.CreateRepositoryCreationTemplateResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.create_repository_creation_template

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.create_repository_creation_template.async_create_repository_creation_template(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateRepositoryCreationTemplate")
        )
        input_: capo_ecr.types.create_repository_creation_template_request.CreateRepositoryCreationTemplateRequest = {
            "prefix": prefix,
            "applied_for": applied_for,
        }
        if description is not None:
            input_["description"] = description
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if resource_tags is not None:
            input_["resource_tags"] = resource_tags
        if image_tag_mutability is not None:
            input_["image_tag_mutability"] = image_tag_mutability
        if image_tag_mutability_exclusion_filters is not None:
            input_["image_tag_mutability_exclusion_filters"] = (
                image_tag_mutability_exclusion_filters
            )
        if repository_policy is not None:
            input_["repository_policy"] = repository_policy
        if lifecycle_policy is not None:
            input_["lifecycle_policy"] = lifecycle_policy
        if custom_role_arn is not None:
            input_["custom_role_arn"] = custom_role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_lifecycle_policy(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> (
        "capo_ecr.types.delete_lifecycle_policy_response.DeleteLifecyclePolicyResponse"
    ):
        """<p>Deletes the lifecycle policy associated with the specified repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.lifecycle_policy_not_found_exception.LifecyclePolicyNotFoundException: <p>The lifecycle policy could not be found, and no policy is set to the repository.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.delete_lifecycle_policy_request.DeleteLifecyclePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.delete_lifecycle_policy_response.DeleteLifecyclePolicyResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_lifecycle_policy

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_lifecycle_policy.async_delete_lifecycle_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteLifecyclePolicy")
        )
        input_: capo_ecr.types.delete_lifecycle_policy_request.DeleteLifecyclePolicyRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_pull_through_cache_rule(
        self,
        ecr_repository_prefix: "capo_ecr.types.pull_through_cache_rule_repository_prefix.PullThroughCacheRuleRepositoryPrefix",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.delete_pull_through_cache_rule_response.DeletePullThroughCacheRuleResponse":
        """<p>Deletes a pull through cache rule.</p>

        Args:
            ecr_repository_prefix (str): <p>The Amazon ECR repository prefix associated with the pull through cache rule to delete.</p>
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the pull through cache rule. If you do not specify a registry, the default registry is assumed.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.pull_through_cache_rule_not_found_exception.PullThroughCacheRuleNotFoundException: <p>The pull through cache rule was not found. Specify a valid pull through cache rule and try again.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.delete_pull_through_cache_rule_request.DeletePullThroughCacheRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.delete_pull_through_cache_rule_response.DeletePullThroughCacheRuleResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_pull_through_cache_rule

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_pull_through_cache_rule.async_delete_pull_through_cache_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePullThroughCacheRule")
        )
        input_: capo_ecr.types.delete_pull_through_cache_rule_request.DeletePullThroughCacheRuleRequest = {
            "ecr_repository_prefix": ecr_repository_prefix
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_registry_policy(
        self, *, config_overrides: Optional[AsyncECRClientConfig] = None
    ) -> "capo_ecr.types.delete_registry_policy_response.DeleteRegistryPolicyResponse":
        """<p>Deletes the registry permissions policy.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.registry_policy_not_found_exception.RegistryPolicyNotFoundException: <p>The registry doesn't have an associated registry policy.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.delete_registry_policy_request.DeleteRegistryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.delete_registry_policy_response.DeleteRegistryPolicyResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_registry_policy

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_registry_policy.async_delete_registry_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRegistryPolicy")
        )
        input_: capo_ecr.types.delete_registry_policy_request.DeleteRegistryPolicyRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_repository(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        force: Optional["capo_ecr.types.force_flag.ForceFlag"] = None,
    ) -> "capo_ecr.types.delete_repository_response.DeleteRepositoryResponse":
        """<p>Deletes a repository. If the repository isn't empty, you must either delete the contents of the repository or use the <code>force</code> option to delete the repository and have Amazon ECR delete all of its contents on your behalf.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository to delete. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository to delete.</p>
            force (bool, optional): <p>If true, deleting the repository force deletes the contents of the repository. If false, the repository must be empty before attempting to delete it.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.kms_exception.KmsException: <p>The operation failed due to a KMS exception.</p>
            capo_ecr.errors.repository_not_empty_exception.RepositoryNotEmptyException: <p>The specified repository contains images. To delete a repository that contains images, you must force the deletion with the <code>force</code> parameter.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To force delete a repository
            This example force deletes a repository named ubuntu in the default registry for an account. The force parameter is required if the repository contains images.

            >>> await client.delete_repository(repository_name='ubuntu', force=True)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.delete_repository_request.DeleteRepositoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.delete_repository_response.DeleteRepositoryResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_repository

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_repository.async_delete_repository(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRepository")
        )
        input_: capo_ecr.types.delete_repository_request.DeleteRepositoryRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if force is not None:
            input_["force"] = force

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_repository_creation_template(
        self,
        prefix: "capo_ecr.types.prefix.Prefix",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.delete_repository_creation_template_response.DeleteRepositoryCreationTemplateResponse":
        """<p>Deletes a repository creation template.</p>

        Args:
            prefix (str): <p>The repository namespace prefix associated with the repository creation template.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.template_not_found_exception.TemplateNotFoundException: <p>The specified repository creation template can't be found. Verify the registry ID and prefix and try again.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.delete_repository_creation_template_request.DeleteRepositoryCreationTemplateRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.delete_repository_creation_template_response.DeleteRepositoryCreationTemplateResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_repository_creation_template

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_repository_creation_template.async_delete_repository_creation_template(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRepositoryCreationTemplate")
        )
        input_: capo_ecr.types.delete_repository_creation_template_request.DeleteRepositoryCreationTemplateRequest = {
            "prefix": prefix
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_repository_policy(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.delete_repository_policy_response.DeleteRepositoryPolicyResponse":
        """<p>Deletes the repository policy associated with the specified repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository policy to delete. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository that is associated with the repository policy to delete.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.repository_policy_not_found_exception.RepositoryPolicyNotFoundException: <p>The specified repository and registry combination does not have an associated repository policy.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete the policy associated with a repository
            This example deletes the policy associated with the repository named ubuntu in the current account.

            >>> await client.delete_repository_policy(repository_name='ubuntu')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.delete_repository_policy_request.DeleteRepositoryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.delete_repository_policy_response.DeleteRepositoryPolicyResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_repository_policy

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_repository_policy.async_delete_repository_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRepositoryPolicy")
        )
        input_: capo_ecr.types.delete_repository_policy_request.DeleteRepositoryPolicyRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_signing_configuration(
        self, *, config_overrides: Optional[AsyncECRClientConfig] = None
    ) -> "capo_ecr.types.delete_signing_configuration_response.DeleteSigningConfigurationResponse":
        """<p>Deletes the registry's signing configuration. Images pushed after deletion of the signing configuration will no longer be automatically signed.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/managed-signing.html">Managed signing</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p> <note> <p>Deleting the signing configuration does not affect existing image signatures.</p> </note>

        Raises:
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.signing_configuration_not_found_exception.SigningConfigurationNotFoundException: <p>The specified signing configuration was not found. This occurs when attempting to retrieve or delete a signing configuration that does not exist.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.delete_signing_configuration_request.DeleteSigningConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.delete_signing_configuration_response.DeleteSigningConfigurationResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_signing_configuration

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.delete_signing_configuration.async_delete_signing_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSigningConfiguration")
        )
        input_: capo_ecr.types.delete_signing_configuration_request.DeleteSigningConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deregister_pull_time_update_exclusion(
        self,
        principal_arn: "capo_ecr.types.principal_arn.PrincipalArn",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.deregister_pull_time_update_exclusion_response.DeregisterPullTimeUpdateExclusionResponse":
        """<p>Removes a principal from the pull time update exclusion list for a registry. Once removed, Amazon ECR will resume updating the pull time if the specified principal pulls an image.</p>

        Args:
            principal_arn (str): <p>The ARN of the IAM principal to remove from the pull time update exclusion list.</p>

        Raises:
            capo_ecr.errors.exclusion_not_found_exception.ExclusionNotFoundException: <p>The specified pull time update exclusion was not found.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To remove a principal from the pull time exclusion list
            This example removes an IAM role from the pull time update exclusion list. Amazon ECR will resume recording image pull timestamps for this principal.

            >>> await client.deregister_pull_time_update_exclusion(principal_arn='arn:aws:iam::012345678910:role/ECRAccess')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.deregister_pull_time_update_exclusion_request.DeregisterPullTimeUpdateExclusionRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.deregister_pull_time_update_exclusion_response.DeregisterPullTimeUpdateExclusionResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.deregister_pull_time_update_exclusion

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.deregister_pull_time_update_exclusion.async_deregister_pull_time_update_exclusion(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeregisterPullTimeUpdateExclusion")
        )
        input_: capo_ecr.types.deregister_pull_time_update_exclusion_request.DeregisterPullTimeUpdateExclusionRequest = {
            "principal_arn": principal_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_image_replication_status(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_id: "capo_ecr.types.image_identifier.ImageIdentifier",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.describe_image_replication_status_response.DescribeImageReplicationStatusResponse":
        """<p>Returns the replication status for a specified image.</p>

        Args:
            repository_name (str): <p>The name of the repository that the image is in.</p>
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry. If you do not specify a registry, the default registry is assumed.</p>

        Raises:
            capo_ecr.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested does not exist in the specified repository.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.describe_image_replication_status_request.DescribeImageReplicationStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.describe_image_replication_status_response.DescribeImageReplicationStatusResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_image_replication_status

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_image_replication_status.async_describe_image_replication_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImageReplicationStatus")
        )
        input_: capo_ecr.types.describe_image_replication_status_request.DescribeImageReplicationStatusRequest = {
            "repository_name": repository_name,
            "image_id": image_id,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_images(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        image_ids: Optional[
            "capo_ecr.types.image_identifier_list.ImageIdentifierList"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
        filter: Optional[
            "capo_ecr.types.describe_images_filter.DescribeImagesFilter"
        ] = None,
    ) -> "capo_ecr.types.describe_images_response.DescribeImagesResponse":
        """<p>Returns metadata about the images in a repository.</p> <note> <p>Starting with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the <code>docker images</code> command shows the uncompressed image size. Therefore, Docker might return a larger image than the image shown in the Amazon Web Services Management Console.</p> </note> <important> <p>The new version of Amazon ECR <i>Basic Scanning</i> doesn't use the <a>ImageDetail$imageScanFindingsSummary</a> and <a>ImageDetail$imageScanStatus</a> attributes from the API response to return scan results. Use the <a>DescribeImageScanFindings</a> API instead. For more information about Amazon Web Services native basic scanning, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html"> Scan images for software vulnerabilities in Amazon ECR</a>.</p> </important>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository in which to describe images. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The repository that contains the images to describe.</p>
            image_ids (list[capo_ecr.types.image_identifier.ImageIdentifier], optional): <p>The list of image IDs for the requested repository.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>DescribeImages</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return. This option cannot be used when you specify images with <code>imageIds</code>.</p>
            max_results (int, optional): <p>The maximum number of repository results returned by <code>DescribeImages</code> in paginated output. When this parameter is used, <code>DescribeImages</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>DescribeImages</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter is not used, then <code>DescribeImages</code> returns up to 100 results and a <code>nextToken</code> value, if applicable. This option cannot be used when you specify images with <code>imageIds</code>.</p>
            filter (capo_ecr.types.describe_images_filter.DescribeImagesFilter, optional): <p>The filter key and value with which to filter your <code>DescribeImages</code> results.</p>

        Raises:
            capo_ecr.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested does not exist in the specified repository.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.describe_images_request.DescribeImagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.describe_images_response.DescribeImagesResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_images

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_images.async_describe_images(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImages")
        )
        input_: capo_ecr.types.describe_images_request.DescribeImagesRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if image_ids is not None:
            input_["image_ids"] = image_ids
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if filter is not None:
            input_["filter"] = filter

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_images(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        image_ids: Optional[
            "capo_ecr.types.image_identifier_list.ImageIdentifierList"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
        filter: Optional[
            "capo_ecr.types.describe_images_filter.DescribeImagesFilter"
        ] = None,
    ) -> "AsyncIterator[capo_ecr.types.image_detail.ImageDetail]":
        _token = next_token
        while True:
            _response = await self.describe_images(
                repository_name=repository_name,
                config_overrides=config_overrides,
                registry_id=registry_id,
                image_ids=image_ids,
                next_token=_token,
                max_results=max_results,
                filter=filter,
            )
            _page = _resolve_path(_response, ("image_details",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_image_scan_findings(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_id: "capo_ecr.types.image_identifier.ImageIdentifier",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr.types.describe_image_scan_findings_response.DescribeImageScanFindingsResponse":
        """<p>Returns the scan findings for the specified image.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository in which to describe the image scan findings for. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The repository for the image for which to describe the scan findings.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>DescribeImageScanFindings</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of image scan results returned by <code>DescribeImageScanFindings</code> in paginated output. When this parameter is used, <code>DescribeImageScanFindings</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>DescribeImageScanFindings</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter is not used, then <code>DescribeImageScanFindings</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>

        Raises:
            capo_ecr.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested does not exist in the specified repository.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.scan_not_found_exception.ScanNotFoundException: <p>The specified image scan could not be found. Ensure that image scanning is enabled on the repository and try again.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.describe_image_scan_findings_request.DescribeImageScanFindingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.describe_image_scan_findings_response.DescribeImageScanFindingsResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_image_scan_findings

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_image_scan_findings.async_describe_image_scan_findings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImageScanFindings")
        )
        input_: capo_ecr.types.describe_image_scan_findings_request.DescribeImageScanFindingsRequest = {
            "repository_name": repository_name,
            "image_id": image_id,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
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

    async def iter_describe_image_scan_findings(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_id: "capo_ecr.types.image_identifier.ImageIdentifier",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr.types.describe_image_scan_findings_response.DescribeImageScanFindingsResponse]":
        _token = next_token
        while True:
            _response = await self.describe_image_scan_findings(
                repository_name=repository_name,
                config_overrides=config_overrides,
                registry_id=registry_id,
                image_id=image_id,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def wait_until_image_scan_complete(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_id: "capo_ecr.types.image_identifier.ImageIdentifier",
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 120,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr.types.describe_image_scan_findings_response.DescribeImageScanFindingsResponse":
        """Wait until an image scan is complete and findings can be accessed

        Args:
            repository_name (str): <p>The repository for the image for which to describe the scan findings.</p>
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository in which to describe the image scan findings for. If you do not specify a registry, the default registry is assumed.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>DescribeImageScanFindings</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of image scan results returned by <code>DescribeImageScanFindings</code> in paginated output. When this parameter is used, <code>DescribeImageScanFindings</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>DescribeImageScanFindings</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter is not used, then <code>DescribeImageScanFindings</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_ecr.types.describe_image_scan_findings_response.DescribeImageScanFindingsResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_image_scan_findings(  # noqa: F841
                    repository_name=repository_name,
                    config_overrides=config_overrides,
                    registry_id=registry_id,
                    image_id=image_id,
                    next_token=next_token,
                    max_results=max_results,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("image_scan_status.status", op_output),
                "stringEquals",
                "COMPLETE",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("image_scan_status.status", op_output),
                "stringEquals",
                "FAILED",
            ):
                raise WaiterFailedError(
                    "image_scan_complete",
                    "output imageScanStatus.status stringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("image_scan_complete", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def describe_image_signing_status(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_id: "capo_ecr.types.image_identifier.ImageIdentifier",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.describe_image_signing_status_response.DescribeImageSigningStatusResponse":
        """<p>Returns the signing status for a specified image. If the image matched signing rules that reference different signing profiles, a status is returned for each profile.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/managed-signing.html">Managed signing</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Args:
            repository_name (str): <p>The name of the repository that contains the image.</p>
            image_id (capo_ecr.types.image_identifier.ImageIdentifier): <p>An object containing identifying information for an image.</p>
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.</p>

        Raises:
            capo_ecr.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested does not exist in the specified repository.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.describe_image_signing_status_request.DescribeImageSigningStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.describe_image_signing_status_response.DescribeImageSigningStatusResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_image_signing_status

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_image_signing_status.async_describe_image_signing_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImageSigningStatus")
        )
        input_: capo_ecr.types.describe_image_signing_status_request.DescribeImageSigningStatusRequest = {
            "repository_name": repository_name,
            "image_id": image_id,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_pull_through_cache_rules(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        ecr_repository_prefixes: Optional[
            "capo_ecr.types.pull_through_cache_rule_repository_prefix_list.PullThroughCacheRuleRepositoryPrefixList"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr.types.describe_pull_through_cache_rules_response.DescribePullThroughCacheRulesResponse":
        """<p>Returns the pull through cache rules for a registry.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry to return the pull through cache rules for. If you do not specify a registry, the default registry is assumed.</p>
            ecr_repository_prefixes (list[str], optional): <p>The Amazon ECR repository prefixes associated with the pull through cache rules to return. If no repository prefix value is specified, all pull through cache rules are returned.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>DescribePullThroughCacheRulesRequest</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is null when there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of pull through cache rules returned by <code>DescribePullThroughCacheRulesRequest</code> in paginated output. When this parameter is used, <code>DescribePullThroughCacheRulesRequest</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>DescribePullThroughCacheRulesRequest</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter is not used, then <code>DescribePullThroughCacheRulesRequest</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.pull_through_cache_rule_not_found_exception.PullThroughCacheRuleNotFoundException: <p>The pull through cache rule was not found. Specify a valid pull through cache rule and try again.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.describe_pull_through_cache_rules_request.DescribePullThroughCacheRulesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.describe_pull_through_cache_rules_response.DescribePullThroughCacheRulesResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_pull_through_cache_rules

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_pull_through_cache_rules.async_describe_pull_through_cache_rules(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribePullThroughCacheRules")
        )
        input_: capo_ecr.types.describe_pull_through_cache_rules_request.DescribePullThroughCacheRulesRequest = {}
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if ecr_repository_prefixes is not None:
            input_["ecr_repository_prefixes"] = ecr_repository_prefixes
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

    async def iter_describe_pull_through_cache_rules(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        ecr_repository_prefixes: Optional[
            "capo_ecr.types.pull_through_cache_rule_repository_prefix_list.PullThroughCacheRuleRepositoryPrefixList"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr.types.pull_through_cache_rule.PullThroughCacheRule]":
        _token = next_token
        while True:
            _response = await self.describe_pull_through_cache_rules(
                config_overrides=config_overrides,
                registry_id=registry_id,
                ecr_repository_prefixes=ecr_repository_prefixes,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("pull_through_cache_rules",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_registry(
        self, *, config_overrides: Optional[AsyncECRClientConfig] = None
    ) -> "capo_ecr.types.describe_registry_response.DescribeRegistryResponse":
        """<p>Describes the settings for a registry. The replication configuration for a repository can be created or updated with the <a>PutReplicationConfiguration</a> API action.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.describe_registry_request.DescribeRegistryRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.describe_registry_response.DescribeRegistryResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_registry

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_registry.async_describe_registry(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeRegistry")
        )
        input_: capo_ecr.types.describe_registry_request.DescribeRegistryRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_replication_backfill_results(
        self,
        replication_backfill_id: "capo_ecr.types.replication_backfill_id.ReplicationBackfillId",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        result_status_filter: Optional[
            "capo_ecr.types.replication_backfill_result_status.ReplicationBackfillResultStatus"
        ] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
    ) -> "capo_ecr.types.describe_replication_backfill_results_response.DescribeReplicationBackfillResultsResponse":
        """<p>Returns the status, progress, and per-image results for a replication backfill. The backfill to describe is identified by the <code>replicationBackfillId</code> returned by the <a>StartReplicationBackfill</a> operation.</p> <note> <p>The per-image results are available only after the replication backfill reaches a terminal status.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the replication backfill to describe. If you do not specify a registry, the default registry is assumed.</p>
            replication_backfill_id (str): <p>The ID of the replication backfill to describe.</p>
            result_status_filter (capo_ecr.types.replication_backfill_result_status.ReplicationBackfillResultStatus, optional): <p>The status used to filter the returned results. Each result has a status of <code>COMPLETE</code> or <code>FAILED</code>. If you omit this parameter, results with both statuses are returned.</p>
            max_results (int, optional): <p>The maximum number of replication backfill results returned by <code>DescribeReplicationBackfillResults</code> in paginated output. When this parameter is used, <code>DescribeReplicationBackfillResults</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>DescribeReplicationBackfillResults</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter is not used, then <code>DescribeReplicationBackfillResults</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>DescribeReplicationBackfillResults</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.replication_backfill_not_found_exception.ReplicationBackfillNotFoundException: <p>The specified replication backfill could not be found. Check the specified replication backfill ID and ensure that you are operating on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.describe_replication_backfill_results_request.DescribeReplicationBackfillResultsRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.describe_replication_backfill_results_response.DescribeReplicationBackfillResultsResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_replication_backfill_results

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_replication_backfill_results.async_describe_replication_backfill_results(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeReplicationBackfillResults")
        )
        input_: capo_ecr.types.describe_replication_backfill_results_request.DescribeReplicationBackfillResultsRequest = {
            "replication_backfill_id": replication_backfill_id
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if result_status_filter is not None:
            input_["result_status_filter"] = result_status_filter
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

    async def iter_describe_replication_backfill_results(
        self,
        replication_backfill_id: "capo_ecr.types.replication_backfill_id.ReplicationBackfillId",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        result_status_filter: Optional[
            "capo_ecr.types.replication_backfill_result_status.ReplicationBackfillResultStatus"
        ] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_ecr.types.replication_backfill_result.ReplicationBackfillResult]":
        _token = next_token
        while True:
            _response = await self.describe_replication_backfill_results(
                replication_backfill_id=replication_backfill_id,
                config_overrides=config_overrides,
                registry_id=registry_id,
                result_status_filter=result_status_filter,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("results",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_repositories(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        repository_names: Optional[
            "capo_ecr.types.repository_name_list.RepositoryNameList"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr.types.describe_repositories_response.DescribeRepositoriesResponse":
        """<p>Describes image repositories in a registry.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repositories to be described. If you do not specify a registry, the default registry is assumed.</p>
            repository_names (list[str], optional): <p>A list of repositories to describe. If this parameter is omitted, then all repositories in a registry are described.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>DescribeRepositories</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return. This option cannot be used when you specify repositories with <code>repositoryNames</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of repository results returned by <code>DescribeRepositories</code> in paginated output. When this parameter is used, <code>DescribeRepositories</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>DescribeRepositories</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter is not used, then <code>DescribeRepositories</code> returns up to 100 results and a <code>nextToken</code> value, if applicable. This option cannot be used when you specify repositories with <code>repositoryNames</code>.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To describe all repositories in the current account
            The following example obtains a list and description of all repositories in the default registry to which the current user has access.

            >>> await client.describe_repositories()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.describe_repositories_request.DescribeRepositoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.describe_repositories_response.DescribeRepositoriesResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_repositories

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_repositories.async_describe_repositories(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeRepositories")
        )
        input_: capo_ecr.types.describe_repositories_request.DescribeRepositoriesRequest = {}
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_names is not None:
            input_["repository_names"] = repository_names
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

    async def iter_describe_repositories(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        repository_names: Optional[
            "capo_ecr.types.repository_name_list.RepositoryNameList"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr.types.repository.Repository]":
        _token = next_token
        while True:
            _response = await self.describe_repositories(
                config_overrides=config_overrides,
                registry_id=registry_id,
                repository_names=repository_names,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("repositories",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_repository_creation_templates(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        prefixes: Optional["capo_ecr.types.prefix_list.PrefixList"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr.types.describe_repository_creation_templates_response.DescribeRepositoryCreationTemplatesResponse":
        """<p>Returns details about the repository creation templates in a registry. The <code>prefixes</code> request parameter can be used to return the details for a specific repository creation template.</p>

        Args:
            prefixes (list[str], optional): <p>The repository namespace prefixes associated with the repository creation templates to describe. If this value is not specified, all repository creation templates are returned.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>DescribeRepositoryCreationTemplates</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of repository results returned by <code>DescribeRepositoryCreationTemplatesRequest</code> in paginated output. When this parameter is used, <code>DescribeRepositoryCreationTemplatesRequest</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>DescribeRepositoryCreationTemplatesRequest</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter is not used, then <code>DescribeRepositoryCreationTemplatesRequest</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.describe_repository_creation_templates_request.DescribeRepositoryCreationTemplatesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.describe_repository_creation_templates_response.DescribeRepositoryCreationTemplatesResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_repository_creation_templates

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.describe_repository_creation_templates.async_describe_repository_creation_templates(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeRepositoryCreationTemplates")
        )
        input_: capo_ecr.types.describe_repository_creation_templates_request.DescribeRepositoryCreationTemplatesRequest = {}
        if prefixes is not None:
            input_["prefixes"] = prefixes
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

    async def iter_describe_repository_creation_templates(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        prefixes: Optional["capo_ecr.types.prefix_list.PrefixList"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr.types.repository_creation_template.RepositoryCreationTemplate]":
        _token = next_token
        while True:
            _response = await self.describe_repository_creation_templates(
                config_overrides=config_overrides,
                prefixes=prefixes,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("repository_creation_templates",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_account_setting(
        self,
        name: "capo_ecr.types.account_setting_name.AccountSettingName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.get_account_setting_response.GetAccountSettingResponse":
        """<p>Retrieves the account setting value for the specified setting name.</p>

        Args:
            name (str): <p>The name of the account setting, such as <code>BASIC_SCAN_TYPE_VERSION</code>, <code>REGISTRY_POLICY_SCOPE</code>, or <code>BLOB_MOUNTING</code>.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.get_account_setting_request.GetAccountSettingRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.get_account_setting_response.GetAccountSettingResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_account_setting

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_account_setting.async_get_account_setting(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccountSetting")
        )
        input_: capo_ecr.types.get_account_setting_request.GetAccountSettingRequest = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_authorization_token(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_ids: Optional[
            "capo_ecr.types.get_authorization_token_registry_id_list.GetAuthorizationTokenRegistryIdList"
        ] = None,
    ) -> (
        "capo_ecr.types.get_authorization_token_response.GetAuthorizationTokenResponse"
    ):
        """<p>Retrieves an authorization token. An authorization token represents your IAM authentication credentials and can be used to access any Amazon ECR registry that your IAM principal has access to. The authorization token is valid for 12 hours.</p> <p>The <code>authorizationToken</code> returned is a base64 encoded string that can be decoded and used in a <code>docker login</code> command to authenticate to a registry. The CLI offers an <code>get-login-password</code> command that simplifies the login process. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/Registries.html#registry_auth">Registry authentication</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Args:
            registry_ids (list[str], optional): <p>A list of Amazon Web Services account IDs that are associated with the registries for which to get AuthorizationData objects. If you do not specify a registry, the default registry is assumed.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.get_authorization_token_request.GetAuthorizationTokenRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.get_authorization_token_response.GetAuthorizationTokenResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_authorization_token

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_authorization_token.async_get_authorization_token(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAuthorizationToken")
        )
        input_: capo_ecr.types.get_authorization_token_request.GetAuthorizationTokenRequest = {}
        if registry_ids is not None:
            input_["registry_ids"] = registry_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_download_url_for_layer(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        layer_digest: "capo_ecr.types.layer_digest.LayerDigest",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.get_download_url_for_layer_response.GetDownloadUrlForLayerResponse":
        """<p>Retrieves the pre-signed Amazon S3 download URL corresponding to an image layer. You can only get URLs for image layers that are referenced in an image.</p> <p>When an image is pulled, the GetDownloadUrlForLayer API is called once per image layer that is not already cached.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the image layer to download. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository that is associated with the image layer to download.</p>
            layer_digest (str): <p>The digest of the image layer to download.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.layer_inaccessible_exception.LayerInaccessibleException: <p>The specified layer is not available because it is not associated with an image. Unassociated image layers may be cleaned up at any time.</p>
            capo_ecr.errors.layers_not_found_exception.LayersNotFoundException: <p>The specified layers could not be found, or the specified layer is not valid for this repository.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.unable_to_get_upstream_layer_exception.UnableToGetUpstreamLayerException: <p>There was an issue getting the upstream layer matching the pull through cache rule.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.get_download_url_for_layer_request.GetDownloadUrlForLayerRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.get_download_url_for_layer_response.GetDownloadUrlForLayerResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_download_url_for_layer

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_download_url_for_layer.async_get_download_url_for_layer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDownloadUrlForLayer")
        )
        input_: capo_ecr.types.get_download_url_for_layer_request.GetDownloadUrlForLayerRequest = {
            "repository_name": repository_name,
            "layer_digest": layer_digest,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_lifecycle_policy(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.get_lifecycle_policy_response.GetLifecyclePolicyResponse":
        """<p>Retrieves the lifecycle policy for the specified repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.lifecycle_policy_not_found_exception.LifecyclePolicyNotFoundException: <p>The lifecycle policy could not be found, and no policy is set to the repository.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.get_lifecycle_policy_request.GetLifecyclePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.get_lifecycle_policy_response.GetLifecyclePolicyResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_lifecycle_policy

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_lifecycle_policy.async_get_lifecycle_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLifecyclePolicy")
        )
        input_: capo_ecr.types.get_lifecycle_policy_request.GetLifecyclePolicyRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_lifecycle_policy_preview(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        image_ids: Optional[
            "capo_ecr.types.image_identifier_list.ImageIdentifierList"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_ecr.types.lifecycle_preview_max_results.LifecyclePreviewMaxResults"
        ] = None,
        filter: Optional[
            "capo_ecr.types.lifecycle_policy_preview_filter.LifecyclePolicyPreviewFilter"
        ] = None,
    ) -> "capo_ecr.types.get_lifecycle_policy_preview_response.GetLifecyclePolicyPreviewResponse":
        """<p>Retrieves the results of the lifecycle policy preview request for the specified repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository.</p>
            image_ids (list[capo_ecr.types.image_identifier.ImageIdentifier], optional): <p>The list of imageIDs to be included.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>GetLifecyclePolicyPreviewRequest</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return. This option cannot be used when you specify images with <code>imageIds</code>.</p>
            max_results (int, optional): <p>The maximum number of repository results returned by <code>GetLifecyclePolicyPreviewRequest</code> in paginated output. When this parameter is used, <code>GetLifecyclePolicyPreviewRequest</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>GetLifecyclePolicyPreviewRequest</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 100. If this parameter is not used, then <code>GetLifecyclePolicyPreviewRequest</code> returns up to 100 results and a <code>nextToken</code> value, if applicable. This option cannot be used when you specify images with <code>imageIds</code>.</p>
            filter (capo_ecr.types.lifecycle_policy_preview_filter.LifecyclePolicyPreviewFilter, optional): <p>An optional parameter that filters results based on image tag status and all tags, if tagged.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.lifecycle_policy_preview_not_found_exception.LifecyclePolicyPreviewNotFoundException: <p>There is no dry run for this repository.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.get_lifecycle_policy_preview_request.GetLifecyclePolicyPreviewRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.get_lifecycle_policy_preview_response.GetLifecyclePolicyPreviewResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_lifecycle_policy_preview

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_lifecycle_policy_preview.async_get_lifecycle_policy_preview(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetLifecyclePolicyPreview")
        )
        input_: capo_ecr.types.get_lifecycle_policy_preview_request.GetLifecyclePolicyPreviewRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if image_ids is not None:
            input_["image_ids"] = image_ids
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if filter is not None:
            input_["filter"] = filter

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_lifecycle_policy_preview(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        image_ids: Optional[
            "capo_ecr.types.image_identifier_list.ImageIdentifierList"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_ecr.types.lifecycle_preview_max_results.LifecyclePreviewMaxResults"
        ] = None,
        filter: Optional[
            "capo_ecr.types.lifecycle_policy_preview_filter.LifecyclePolicyPreviewFilter"
        ] = None,
    ) -> "AsyncIterator[capo_ecr.types.lifecycle_policy_preview_result.LifecyclePolicyPreviewResult]":
        _token = next_token
        while True:
            _response = await self.get_lifecycle_policy_preview(
                repository_name=repository_name,
                config_overrides=config_overrides,
                registry_id=registry_id,
                image_ids=image_ids,
                next_token=_token,
                max_results=max_results,
                filter=filter,
            )
            _page = _resolve_path(_response, ("preview_results",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def wait_until_lifecycle_policy_preview_complete(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 120,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        image_ids: Optional[
            "capo_ecr.types.image_identifier_list.ImageIdentifierList"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_ecr.types.lifecycle_preview_max_results.LifecyclePreviewMaxResults"
        ] = None,
        filter: Optional[
            "capo_ecr.types.lifecycle_policy_preview_filter.LifecyclePolicyPreviewFilter"
        ] = None,
    ) -> "capo_ecr.types.get_lifecycle_policy_preview_response.GetLifecyclePolicyPreviewResponse":
        """Wait until a lifecycle policy preview request is complete and results can be accessed

        Args:
            repository_name (str): <p>The name of the repository.</p>
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.</p>
            image_ids (list[capo_ecr.types.image_identifier.ImageIdentifier], optional): <p>The list of imageIDs to be included.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>GetLifecyclePolicyPreviewRequest</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return. This option cannot be used when you specify images with <code>imageIds</code>.</p>
            max_results (int, optional): <p>The maximum number of repository results returned by <code>GetLifecyclePolicyPreviewRequest</code> in paginated output. When this parameter is used, <code>GetLifecyclePolicyPreviewRequest</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>GetLifecyclePolicyPreviewRequest</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 100. If this parameter is not used, then <code>GetLifecyclePolicyPreviewRequest</code> returns up to 100 results and a <code>nextToken</code> value, if applicable. This option cannot be used when you specify images with <code>imageIds</code>.</p>
            filter (capo_ecr.types.lifecycle_policy_preview_filter.LifecyclePolicyPreviewFilter, optional): <p>An optional parameter that filters results based on image tag status and all tags, if tagged.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_ecr.types.get_lifecycle_policy_preview_response.GetLifecyclePolicyPreviewResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.get_lifecycle_policy_preview(  # noqa: F841
                    repository_name=repository_name,
                    config_overrides=config_overrides,
                    registry_id=registry_id,
                    image_ids=image_ids,
                    next_token=next_token,
                    max_results=max_results,
                    filter=filter,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "COMPLETE"
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("status", op_output), "stringEquals", "FAILED"
            ):
                raise WaiterFailedError(
                    "lifecycle_policy_preview_complete",
                    "output status stringEquals FAILED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "lifecycle_policy_preview_complete", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def get_registry_policy(
        self, *, config_overrides: Optional[AsyncECRClientConfig] = None
    ) -> "capo_ecr.types.get_registry_policy_response.GetRegistryPolicyResponse":
        """<p>Retrieves the permissions policy for a registry.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.registry_policy_not_found_exception.RegistryPolicyNotFoundException: <p>The registry doesn't have an associated registry policy.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.get_registry_policy_request.GetRegistryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.get_registry_policy_response.GetRegistryPolicyResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_registry_policy

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_registry_policy.async_get_registry_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRegistryPolicy")
        )
        input_: capo_ecr.types.get_registry_policy_request.GetRegistryPolicyRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_registry_scanning_configuration(
        self, *, config_overrides: Optional[AsyncECRClientConfig] = None
    ) -> "capo_ecr.types.get_registry_scanning_configuration_response.GetRegistryScanningConfigurationResponse":
        """<p>Retrieves the scanning configuration for a registry.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.get_registry_scanning_configuration_request.GetRegistryScanningConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.get_registry_scanning_configuration_response.GetRegistryScanningConfigurationResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_registry_scanning_configuration

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_registry_scanning_configuration.async_get_registry_scanning_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRegistryScanningConfiguration")
        )
        input_: capo_ecr.types.get_registry_scanning_configuration_request.GetRegistryScanningConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_repository_policy(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.get_repository_policy_response.GetRepositoryPolicyResponse":
        """<p>Retrieves the repository policy for the specified repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository with the policy to retrieve.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.repository_policy_not_found_exception.RepositoryPolicyNotFoundException: <p>The specified repository and registry combination does not have an associated repository policy.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the current policy for a repository
            This example obtains the repository policy for the repository named ubuntu.

            >>> await client.get_repository_policy(repository_name='ubuntu')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.get_repository_policy_request.GetRepositoryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.get_repository_policy_response.GetRepositoryPolicyResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_repository_policy

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_repository_policy.async_get_repository_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRepositoryPolicy")
        )
        input_: capo_ecr.types.get_repository_policy_request.GetRepositoryPolicyRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_signing_configuration(
        self, *, config_overrides: Optional[AsyncECRClientConfig] = None
    ) -> "capo_ecr.types.get_signing_configuration_response.GetSigningConfigurationResponse":
        """<p>Retrieves the registry's signing configuration, which defines rules for automatically signing images using Amazon Web Services Signer.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/managed-signing.html">Managed signing</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.signing_configuration_not_found_exception.SigningConfigurationNotFoundException: <p>The specified signing configuration was not found. This occurs when attempting to retrieve or delete a signing configuration that does not exist.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.get_signing_configuration_request.GetSigningConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.get_signing_configuration_response.GetSigningConfigurationResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_signing_configuration

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.get_signing_configuration.async_get_signing_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSigningConfiguration")
        )
        input_: capo_ecr.types.get_signing_configuration_request.GetSigningConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def initiate_layer_upload(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.initiate_layer_upload_response.InitiateLayerUploadResponse":
        """<p>Notifies Amazon ECR that you intend to upload an image layer.</p> <p>When an image is pushed, the InitiateLayerUpload API is called once per image layer that has not already been uploaded. Whether or not an image layer has been uploaded is determined by the BatchCheckLayerAvailability API action.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry to which you intend to upload layers. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository to which you intend to upload layers.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.kms_exception.KmsException: <p>The operation failed due to a KMS exception.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.initiate_layer_upload_request.InitiateLayerUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.initiate_layer_upload_response.InitiateLayerUploadResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.initiate_layer_upload

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.initiate_layer_upload.async_initiate_layer_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("InitiateLayerUpload")
        )
        input_: capo_ecr.types.initiate_layer_upload_request.InitiateLayerUploadRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_image_referrers(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        subject_id: "capo_ecr.types.subject_identifier.SubjectIdentifier",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        filter: Optional[
            "capo_ecr.types.list_image_referrers_filter.ListImageReferrersFilter"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_ecr.types.fifty_max_results.FiftyMaxResults"
        ] = None,
    ) -> "capo_ecr.types.list_image_referrers_response.ListImageReferrersResponse":
        """<p>Lists the artifacts associated with a specified subject image.</p> <note> <p>The IAM principal invoking this operation must have the <code>ecr:BatchGetImage</code> permission.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository in which to list image referrers. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository that contains the subject image.</p>
            subject_id (capo_ecr.types.subject_identifier.SubjectIdentifier): <p>An object containing the image digest of the subject image for which to retrieve associated artifacts.</p>
            filter (capo_ecr.types.list_image_referrers_filter.ListImageReferrersFilter, optional): <p>The filter key and value with which to filter your <code>ListImageReferrers</code> results. If no filter is specified, only artifacts with <code>ACTIVE</code> status are returned.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>ListImageReferrers</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of image referrer results returned by <code>ListImageReferrers</code> in paginated output. When this parameter is used, <code>ListImageReferrers</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>ListImageReferrers</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 50. If this parameter is not used, then <code>ListImageReferrers</code> returns up to 20 results and a <code>nextToken</code> value, if applicable.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.unable_to_list_upstream_image_referrers_exception.UnableToListUpstreamImageReferrersException: <p>The referrer or referrers were unable to be listed using the pull through cache rule. This is usually caused because of an issue with the Secrets Manager secret containing the credentials for the upstream registry.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list both active and archived artifacts
            This example lists all artifacts including those that have been archived, by specifying the artifactStatus filter as ANY.

            >>> await client.list_image_referrers(repository_name='sample-repo', subject_id={'imageDigest': 'sha256:943e640159415616581703a53fa4ed87e96740655fd67daf2d2146a35337bce5'}, filter={'artifactStatus': 'ANY'})
            To list artifacts associated with a subject image
            This example lists all artifacts (such as Sigstore signatures) that reference a specific container image in the sample-repo repository.

            >>> await client.list_image_referrers(repository_name='sample-repo', subject_id={'imageDigest': 'sha256:943e640159415616581703a53fa4ed87e96740655fd67daf2d2146a35337bce5'})
            To list artifacts of a specific type
            This example lists only Sigstore bundle artifacts associated with a subject image by filtering on the artifact type.

            >>> await client.list_image_referrers(repository_name='sample-repo', subject_id={'imageDigest': 'sha256:943e640159415616581703a53fa4ed87e96740655fd67daf2d2146a35337bce5'}, filter={'artifactTypes': ['application/vnd.dev.sigstore.bundle.v0.3+json']})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.list_image_referrers_request.ListImageReferrersRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.list_image_referrers_response.ListImageReferrersResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_image_referrers

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_image_referrers.async_list_image_referrers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListImageReferrers")
        )
        input_: capo_ecr.types.list_image_referrers_request.ListImageReferrersRequest = {
            "repository_name": repository_name,
            "subject_id": subject_id,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if filter is not None:
            input_["filter"] = filter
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

    async def list_images(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
        filter: Optional["capo_ecr.types.list_images_filter.ListImagesFilter"] = None,
    ) -> "capo_ecr.types.list_images_response.ListImagesResponse":
        """<p>Lists all the image IDs for the specified repository.</p> <p>You can filter images based on whether or not they are tagged by using the <code>tagStatus</code> filter and specifying either <code>TAGGED</code>, <code>UNTAGGED</code> or <code>ANY</code>. For example, you can filter your results to return only <code>UNTAGGED</code> images and then pipe that result to a <a>BatchDeleteImage</a> operation to delete them. Or, you can filter your results to return only <code>TAGGED</code> images to list all of the tags in your repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository in which to list images. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The repository with image IDs to be listed.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>ListImages</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of image results returned by <code>ListImages</code> in paginated output. When this parameter is used, <code>ListImages</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>ListImages</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter is not used, then <code>ListImages</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>
            filter (capo_ecr.types.list_images_filter.ListImagesFilter, optional): <p>The filter key and value with which to filter your <code>ListImages</code> results.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list all images in a repository
            This example lists all of the images in the repository named ubuntu in the default registry in the current account.

            >>> await client.list_images(repository_name='ubuntu')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.list_images_request.ListImagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.list_images_response.ListImagesResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_images

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_images.async_list_images(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListImages")
        )
        input_: capo_ecr.types.list_images_request.ListImagesRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if filter is not None:
            input_["filter"] = filter

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_images(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
        filter: Optional["capo_ecr.types.list_images_filter.ListImagesFilter"] = None,
    ) -> "AsyncIterator[capo_ecr.types.image_identifier.ImageIdentifier]":
        _token = next_token
        while True:
            _response = await self.list_images(
                repository_name=repository_name,
                config_overrides=config_overrides,
                registry_id=registry_id,
                next_token=_token,
                max_results=max_results,
                filter=filter,
            )
            _page = _resolve_path(_response, ("image_ids",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pull_time_update_exclusions(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        max_results: Optional["capo_ecr.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
    ) -> "capo_ecr.types.list_pull_time_update_exclusions_response.ListPullTimeUpdateExclusionsResponse":
        """<p>Lists the IAM principals that are excluded from having their image pull times recorded.</p>

        Args:
            max_results (int, optional): <p>The maximum number of pull time update exclusion results returned by <code>ListPullTimeUpdateExclusions</code> in paginated output. When this parameter is used, <code>ListPullTimeUpdateExclusions</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>ListPullTimeUpdateExclusions</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter is not used, then <code>ListPullTimeUpdateExclusions</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>ListPullTimeUpdateExclusions</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list all pull time update exclusions
            This example lists all IAM principals that are excluded from having their image pull timestamps recorded in the registry.

            >>> await client.list_pull_time_update_exclusions()
            To list pull time update exclusions with pagination
            This example lists pull time update exclusions with pagination, requesting a maximum of 2 results per page.

            >>> await client.list_pull_time_update_exclusions(max_results=2)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.list_pull_time_update_exclusions_request.ListPullTimeUpdateExclusionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.list_pull_time_update_exclusions_response.ListPullTimeUpdateExclusionsResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_pull_time_update_exclusions

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_pull_time_update_exclusions.async_list_pull_time_update_exclusions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPullTimeUpdateExclusions")
        )
        input_: capo_ecr.types.list_pull_time_update_exclusions_request.ListPullTimeUpdateExclusionsRequest = {}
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

    async def list_replication_backfills(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        max_results: Optional[
            "capo_ecr.types.fifty_max_results.FiftyMaxResults"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
    ) -> "capo_ecr.types.list_replication_backfills_response.ListReplicationBackfillsResponse":
        """<p>Lists the replication backfills for a registry, including their status and progress.</p> <note> <p>Replication backfills that have reached a terminal status are retained for 90 days after they end, after which they are no longer returned.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry for which to list replication backfills. If you do not specify a registry, the default registry is assumed.</p>
            max_results (int, optional): <p>The maximum number of replication backfill results returned by <code>ListReplicationBackfills</code> in paginated output. When this parameter is used, <code>ListReplicationBackfills</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>ListReplicationBackfills</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 50. If this parameter is not used, then <code>ListReplicationBackfills</code> returns up to 25 results and a <code>nextToken</code> value, if applicable.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value returned from a previous paginated <code>ListReplicationBackfills</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. This value is <code>null</code> when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.list_replication_backfills_request.ListReplicationBackfillsRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.list_replication_backfills_response.ListReplicationBackfillsResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_replication_backfills

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_replication_backfills.async_list_replication_backfills(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListReplicationBackfills")
        )
        input_: capo_ecr.types.list_replication_backfills_request.ListReplicationBackfillsRequest = {}
        if registry_id is not None:
            input_["registry_id"] = registry_id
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

    async def iter_list_replication_backfills(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        max_results: Optional[
            "capo_ecr.types.fifty_max_results.FiftyMaxResults"
        ] = None,
        next_token: Optional["capo_ecr.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_ecr.types.replication_backfill_summary.ReplicationBackfillSummary]":
        _token = next_token
        while True:
            _response = await self.list_replication_backfills(
                config_overrides=config_overrides,
                registry_id=registry_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("backfills",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        resource_arn: "capo_ecr.types.arn.Arn",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>List the tags for an Amazon ECR resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. Currently, the only supported resource is an Amazon ECR repository.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_ecr.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_account_setting(
        self,
        name: "capo_ecr.types.account_setting_name.AccountSettingName",
        value: "capo_ecr.types.account_setting_value.AccountSettingValue",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.put_account_setting_response.PutAccountSettingResponse":
        """<p>Allows you to change the basic scan type version or registry policy scope.</p>

        Args:
            name (str): <p>The name of the account setting, such as <code>BASIC_SCAN_TYPE_VERSION</code>, <code>REGISTRY_POLICY_SCOPE</code>, or <code>BLOB_MOUNTING</code>.</p>
            value (str): <p>Setting value that is specified. Valid value for basic scan type: <code>AWS_NATIVE</code>. Valid values for registry policy scope: <code>V2</code>. Valid values for blob mounting: <code>ENABLED</code> or <code>DISABLED</code>.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.put_account_setting_request.PutAccountSettingRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.put_account_setting_response.PutAccountSettingResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_account_setting

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_account_setting.async_put_account_setting(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutAccountSetting")
        )
        input_: capo_ecr.types.put_account_setting_request.PutAccountSettingRequest = {
            "name": name,
            "value": value,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_image(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_manifest: "capo_ecr.types.image_manifest.ImageManifest",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        image_manifest_media_type: Optional[
            "capo_ecr.types.media_type.MediaType"
        ] = None,
        image_tag: Optional["capo_ecr.types.image_tag.ImageTag"] = None,
        image_digest: Optional["capo_ecr.types.image_digest.ImageDigest"] = None,
    ) -> "capo_ecr.types.put_image_response.PutImageResponse":
        """<p>Creates or updates the image manifest and tags associated with an image.</p> <p>When an image is pushed and all new image layers have been uploaded, the PutImage API is called once to create or update the image manifest and the tags associated with the image.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository in which to put the image. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository in which to put the image.</p>
            image_manifest (str): <p>The image manifest corresponding to the image to be uploaded.</p>
            image_manifest_media_type (str, optional): <p>The media type of the image manifest. If you push an image manifest that does not contain the <code>mediaType</code> field, you must specify the <code>imageManifestMediaType</code> in the request.</p>
            image_tag (str, optional): <p>The tag to associate with the image. This parameter is optional.</p>
            image_digest (str, optional): <p>The image digest of the image manifest corresponding to the image.</p>

        Raises:
            capo_ecr.errors.image_already_exists_exception.ImageAlreadyExistsException: <p>The specified image has already been pushed, and there were no changes to the manifest or image tag after the last push.</p>
            capo_ecr.errors.image_digest_does_not_match_exception.ImageDigestDoesNotMatchException: <p>The specified image digest does not match the digest that Amazon ECR calculated for the image.</p>
            capo_ecr.errors.image_tag_already_exists_exception.ImageTagAlreadyExistsException: <p>The specified image is tagged with a tag that already exists. The repository is configured for tag immutability.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.kms_exception.KmsException: <p>The operation failed due to a KMS exception.</p>
            capo_ecr.errors.layers_not_found_exception.LayersNotFoundException: <p>The specified layers could not be found, or the specified layer is not valid for this repository.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.referenced_images_not_found_exception.ReferencedImagesNotFoundException: <p>The manifest list is referencing an image that does not exist.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.put_image_request.PutImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.put_image_response.PutImageResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_image

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_image.async_put_image(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutImage")
        )
        input_: capo_ecr.types.put_image_request.PutImageRequest = {
            "repository_name": repository_name,
            "image_manifest": image_manifest,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if image_manifest_media_type is not None:
            input_["image_manifest_media_type"] = image_manifest_media_type
        if image_tag is not None:
            input_["image_tag"] = image_tag
        if image_digest is not None:
            input_["image_digest"] = image_digest

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_image_scanning_configuration(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_scanning_configuration: "capo_ecr.types.image_scanning_configuration.ImageScanningConfiguration",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.put_image_scanning_configuration_response.PutImageScanningConfigurationResponse":
        """<important> <p>The <code>PutImageScanningConfiguration</code> API is being deprecated, in favor of specifying the image scanning configuration at the registry level. For more information, see <a>PutRegistryScanningConfiguration</a>.</p> </important> <p>Updates the image scanning configuration for the specified repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository in which to update the image scanning configuration setting. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository in which to update the image scanning configuration setting.</p>
            image_scanning_configuration (capo_ecr.types.image_scanning_configuration.ImageScanningConfiguration): <p>The image scanning configuration for the repository. This setting determines whether images are scanned for known vulnerabilities after being pushed to the repository.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.put_image_scanning_configuration_request.PutImageScanningConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.put_image_scanning_configuration_response.PutImageScanningConfigurationResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_image_scanning_configuration

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_image_scanning_configuration.async_put_image_scanning_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutImageScanningConfiguration")
        )
        input_: capo_ecr.types.put_image_scanning_configuration_request.PutImageScanningConfigurationRequest = {
            "repository_name": repository_name,
            "image_scanning_configuration": image_scanning_configuration,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_image_tag_mutability(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_tag_mutability: "capo_ecr.types.image_tag_mutability.ImageTagMutability",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        image_tag_mutability_exclusion_filters: Optional[
            "capo_ecr.types.image_tag_mutability_exclusion_filters.ImageTagMutabilityExclusionFilters"
        ] = None,
    ) -> (
        "capo_ecr.types.put_image_tag_mutability_response.PutImageTagMutabilityResponse"
    ):
        """<p>Updates the image tag mutability settings for the specified repository. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-tag-mutability.html">Image tag mutability</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository in which to update the image tag mutability settings. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository in which to update the image tag mutability settings.</p>
            image_tag_mutability (capo_ecr.types.image_tag_mutability.ImageTagMutability): <p>The tag mutability setting for the repository. If <code>MUTABLE</code> is specified, image tags can be overwritten. If <code>IMMUTABLE</code> is specified, all image tags within the repository will be immutable which will prevent them from being overwritten.</p>
            image_tag_mutability_exclusion_filters (list[capo_ecr.types.image_tag_mutability_exclusion_filter.ImageTagMutabilityExclusionFilter], optional): <p>A list of filters that specify which image tags should be excluded from the image tag mutability setting being applied.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.put_image_tag_mutability_request.PutImageTagMutabilityRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.put_image_tag_mutability_response.PutImageTagMutabilityResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_image_tag_mutability

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_image_tag_mutability.async_put_image_tag_mutability(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutImageTagMutability")
        )
        input_: capo_ecr.types.put_image_tag_mutability_request.PutImageTagMutabilityRequest = {
            "repository_name": repository_name,
            "image_tag_mutability": image_tag_mutability,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if image_tag_mutability_exclusion_filters is not None:
            input_["image_tag_mutability_exclusion_filters"] = (
                image_tag_mutability_exclusion_filters
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_lifecycle_policy(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        lifecycle_policy_text: "capo_ecr.types.lifecycle_policy_text.LifecyclePolicyText",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.put_lifecycle_policy_response.PutLifecyclePolicyResponse":
        """<p>Creates or updates the lifecycle policy for the specified repository. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/LifecyclePolicies.html">Lifecycle policy template</a>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository to receive the policy.</p>
            lifecycle_policy_text (str): <p>The JSON repository policy text to apply to the repository.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.put_lifecycle_policy_request.PutLifecyclePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.put_lifecycle_policy_response.PutLifecyclePolicyResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_lifecycle_policy

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_lifecycle_policy.async_put_lifecycle_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutLifecyclePolicy")
        )
        input_: capo_ecr.types.put_lifecycle_policy_request.PutLifecyclePolicyRequest = {
            "repository_name": repository_name,
            "lifecycle_policy_text": lifecycle_policy_text,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_registry_policy(
        self,
        policy_text: "capo_ecr.types.registry_policy_text.RegistryPolicyText",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.put_registry_policy_response.PutRegistryPolicyResponse":
        """<p>Creates or updates the permissions policy for your registry.</p> <p>A registry policy is used to specify permissions for another Amazon Web Services account and is used when configuring cross-account replication. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry-permissions.html">Registry permissions</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Args:
            policy_text (str): <p>The JSON policy text to apply to your registry. The policy text follows the same format as IAM policy text. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/registry-permissions.html">Registry permissions</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.put_registry_policy_request.PutRegistryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.put_registry_policy_response.PutRegistryPolicyResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_registry_policy

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_registry_policy.async_put_registry_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutRegistryPolicy")
        )
        input_: capo_ecr.types.put_registry_policy_request.PutRegistryPolicyRequest = {
            "policy_text": policy_text
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_registry_scanning_configuration(
        self,
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        scan_type: Optional["capo_ecr.types.scan_type.ScanType"] = None,
        rules: Optional[
            "capo_ecr.types.registry_scanning_rule_list.RegistryScanningRuleList"
        ] = None,
    ) -> "capo_ecr.types.put_registry_scanning_configuration_response.PutRegistryScanningConfigurationResponse":
        """<p>Creates or updates the scanning configuration for your private registry.</p>

        Args:
            scan_type (capo_ecr.types.scan_type.ScanType, optional): <p>The scanning type to set for the registry.</p> <p>When a registry scanning configuration is not defined, by default the <code>BASIC</code> scan type is used. When basic scanning is used, you may specify filters to determine which individual repositories, or all repositories, are scanned when new images are pushed to those repositories. Alternatively, you can do manual scans of images with basic scanning.</p> <p>When the <code>ENHANCED</code> scan type is set, Amazon Inspector provides automated vulnerability scanning. You may choose between continuous scanning or scan on push and you may specify filters to determine which individual repositories, or all repositories, are scanned.</p>
            rules (list[capo_ecr.types.registry_scanning_rule.RegistryScanningRule], optional): <p>The scanning rules to use for the registry. A scanning rule is used to determine which repository filters are used and at what frequency scanning will occur.</p>

        Raises:
            capo_ecr.errors.blocked_by_organization_policy_exception.BlockedByOrganizationPolicyException: <p>The operation did not succeed because the account is managed by a organization policy.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.put_registry_scanning_configuration_request.PutRegistryScanningConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.put_registry_scanning_configuration_response.PutRegistryScanningConfigurationResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_registry_scanning_configuration

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_registry_scanning_configuration.async_put_registry_scanning_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutRegistryScanningConfiguration")
        )
        input_: capo_ecr.types.put_registry_scanning_configuration_request.PutRegistryScanningConfigurationRequest = {}
        if scan_type is not None:
            input_["scan_type"] = scan_type
        if rules is not None:
            input_["rules"] = rules

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_replication_configuration(
        self,
        *,
        replication_configuration: "capo_ecr.types.replication_configuration.ReplicationConfiguration",
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.put_replication_configuration_response.PutReplicationConfigurationResponse":
        """<p>Creates or updates the replication configuration for a registry. The existing replication configuration for a repository can be retrieved with the <a>DescribeRegistry</a> API action. The first time the PutReplicationConfiguration API is called, a service-linked IAM role is created in your account for the replication process. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/using-service-linked-roles.html">Using service-linked roles for Amazon ECR</a> in the <i>Amazon Elastic Container Registry User Guide</i>. For more information on the custom role for replication, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/replication-creation-templates.html#roles-creatingrole-user-console">Creating an IAM role for replication</a>.</p> <note> <p>When configuring cross-account replication, the destination account must grant the source account permission to replicate. This permission is controlled using a registry permissions policy. For more information, see <a>PutRegistryPolicy</a>.</p> </note>

        Args:
            replication_configuration (capo_ecr.types.replication_configuration.ReplicationConfiguration): <p>An object representing the replication configuration for a registry.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.put_replication_configuration_request.PutReplicationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.put_replication_configuration_response.PutReplicationConfigurationResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_replication_configuration

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_replication_configuration.async_put_replication_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutReplicationConfiguration")
        )
        input_: capo_ecr.types.put_replication_configuration_request.PutReplicationConfigurationRequest = {
            "replication_configuration": replication_configuration
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_signing_configuration(
        self,
        *,
        signing_configuration: "capo_ecr.types.signing_configuration.SigningConfiguration",
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.put_signing_configuration_response.PutSigningConfigurationResponse":
        """<p>Creates or updates the registry's signing configuration, which defines rules for automatically signing images with Amazon Web Services Signer.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/managed-signing.html">Managed signing</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p> <note> <p>To successfully generate a signature, the IAM principal pushing images must have permission to sign payloads with the Amazon Web Services Signer signing profile referenced in the signing configuration.</p> </note>

        Args:
            signing_configuration (capo_ecr.types.signing_configuration.SigningConfiguration): <p>The signing configuration to assign to the registry.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.put_signing_configuration_request.PutSigningConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.put_signing_configuration_response.PutSigningConfigurationResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_signing_configuration

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.put_signing_configuration.async_put_signing_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutSigningConfiguration")
        )
        input_: capo_ecr.types.put_signing_configuration_request.PutSigningConfigurationRequest = {
            "signing_configuration": signing_configuration
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def register_pull_time_update_exclusion(
        self,
        principal_arn: "capo_ecr.types.principal_arn.PrincipalArn",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.register_pull_time_update_exclusion_response.RegisterPullTimeUpdateExclusionResponse":
        """<p>Adds an IAM principal to the pull time update exclusion list for a registry. Amazon ECR will not record the pull time if an excluded principal pulls an image.</p>

        Args:
            principal_arn (str): <p>The ARN of the IAM principal to exclude from having image pull times recorded.</p>

        Raises:
            capo_ecr.errors.exclusion_already_exists_exception.ExclusionAlreadyExistsException: <p>The specified pull time update exclusion already exists for the registry.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.register_pull_time_update_exclusion_request.RegisterPullTimeUpdateExclusionRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.register_pull_time_update_exclusion_response.RegisterPullTimeUpdateExclusionResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.register_pull_time_update_exclusion

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.register_pull_time_update_exclusion.async_register_pull_time_update_exclusion(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RegisterPullTimeUpdateExclusion")
        )
        input_: capo_ecr.types.register_pull_time_update_exclusion_request.RegisterPullTimeUpdateExclusionRequest = {
            "principal_arn": principal_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def set_repository_policy(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        policy_text: "capo_ecr.types.repository_policy_text.RepositoryPolicyText",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        force: Optional["capo_ecr.types.force_flag.ForceFlag"] = None,
    ) -> "capo_ecr.types.set_repository_policy_response.SetRepositoryPolicyResponse":
        """<p>Applies a repository policy to the specified repository to control access permissions. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policies.html">Amazon ECR Repository policies</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository to receive the policy.</p>
            policy_text (str): <p>The JSON repository policy text to apply to the repository. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policy-examples.html">Amazon ECR repository policies</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>
            force (bool, optional): <p>If the policy you are attempting to set on a repository policy would prevent you from setting another policy in the future, you must force the <a>SetRepositoryPolicy</a> operation. This is intended to prevent accidental repository lock outs.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.set_repository_policy_request.SetRepositoryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.set_repository_policy_response.SetRepositoryPolicyResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.set_repository_policy

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.set_repository_policy.async_set_repository_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SetRepositoryPolicy")
        )
        input_: capo_ecr.types.set_repository_policy_request.SetRepositoryPolicyRequest = {
            "repository_name": repository_name,
            "policy_text": policy_text,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if force is not None:
            input_["force"] = force

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_image_scan(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_id: "capo_ecr.types.image_identifier.ImageIdentifier",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.start_image_scan_response.StartImageScanResponse":
        """<p>Starts a basic image vulnerability scan.</p> <p> A basic image scan can only be started once per 24 hours on an individual image. This limit includes if an image was scanned on initial push. You can start up to 100,000 basic scans per 24 hours. This limit includes both scans on initial push and scans initiated by the StartImageScan API. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-basic.html">Basic scanning</a> in the <i>Amazon Elastic Container Registry User Guide</i>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository in which to start an image scan request. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository that contains the images to scan.</p>

        Raises:
            capo_ecr.errors.image_archived_exception.ImageArchivedException: <p>The specified image is archived and cannot be scanned.</p>
            capo_ecr.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested does not exist in the specified repository.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.unsupported_image_type_exception.UnsupportedImageTypeException: <p>The image is of a type that cannot be scanned.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.start_image_scan_request.StartImageScanRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.start_image_scan_response.StartImageScanResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.start_image_scan

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.start_image_scan.async_start_image_scan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartImageScan")
        )
        input_: capo_ecr.types.start_image_scan_request.StartImageScanRequest = {
            "repository_name": repository_name,
            "image_id": image_id,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_lifecycle_policy_preview(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        lifecycle_policy_text: Optional[
            "capo_ecr.types.lifecycle_policy_text.LifecyclePolicyText"
        ] = None,
    ) -> "capo_ecr.types.start_lifecycle_policy_preview_response.StartLifecyclePolicyPreviewResponse":
        """<p>Starts a preview of a lifecycle policy for the specified repository. This allows you to see the results before associating the lifecycle policy with the repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository to be evaluated.</p>
            lifecycle_policy_text (str, optional): <p>The policy to be evaluated against. If you do not specify a policy, the current policy for the repository is used.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.lifecycle_policy_not_found_exception.LifecyclePolicyNotFoundException: <p>The lifecycle policy could not be found, and no policy is set to the repository.</p>
            capo_ecr.errors.lifecycle_policy_preview_in_progress_exception.LifecyclePolicyPreviewInProgressException: <p>The previous lifecycle policy preview request has not completed. Wait and try again.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.start_lifecycle_policy_preview_request.StartLifecyclePolicyPreviewRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.start_lifecycle_policy_preview_response.StartLifecyclePolicyPreviewResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.start_lifecycle_policy_preview

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.start_lifecycle_policy_preview.async_start_lifecycle_policy_preview(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartLifecyclePolicyPreview")
        )
        input_: capo_ecr.types.start_lifecycle_policy_preview_request.StartLifecyclePolicyPreviewRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if lifecycle_policy_text is not None:
            input_["lifecycle_policy_text"] = lifecycle_policy_text

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_replication_backfill(
        self,
        *,
        destination: "capo_ecr.types.replication_destination.ReplicationDestination",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.start_replication_backfill_response.StartReplicationBackfillResponse":
        """<p>Starts a replication backfill for a registry. A replication backfill replicates a registry's existing images that match its replication configuration to the specified destination. Use the <a>DescribeReplicationBackfillResults</a> operation to monitor the progress of a replication backfill, and to retrieve its per-image results after it reaches a terminal status.</p> <note> <p>The destination must already be configured in the registry's replication configuration.</p> </note> <note> <p>Only one replication backfill can be in progress for a given destination Region at a time. Starting a replication backfill for a destination Region that already has one in progress fails with a <code>ReplicationBackfillInProgressException</code>. In addition, a registry can have at most 10 replication backfills in progress at once. Starting a replication backfill that would exceed this limit fails with a <code>LimitExceededException</code>.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry from which to start the replication backfill. If you do not specify a registry, the default registry is assumed.</p>
            destination (capo_ecr.types.replication_destination.ReplicationDestination): <p>The destination Region and registry to which the images are replicated.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.replication_backfill_in_progress_exception.ReplicationBackfillInProgressException: <p>A replication backfill is already in progress for the specified destination Region. This occurs because only one replication backfill can be in progress for a given destination Region at a time. Wait for the in progress backfill to reach a terminal status, or stop it with the <a>StopReplicationBackfill</a> operation, before starting another one.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.start_replication_backfill_request.StartReplicationBackfillRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.start_replication_backfill_response.StartReplicationBackfillResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.start_replication_backfill

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.start_replication_backfill.async_start_replication_backfill(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartReplicationBackfill")
        )
        input_: capo_ecr.types.start_replication_backfill_request.StartReplicationBackfillRequest = {
            "destination": destination
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_replication_backfill(
        self,
        replication_backfill_id: "capo_ecr.types.replication_backfill_id.ReplicationBackfillId",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.stop_replication_backfill_response.StopReplicationBackfillResponse":
        """<p>Stops an in progress replication backfill for a registry. The backfill to stop is identified by the <code>replicationBackfillId</code> returned by the <a>StartReplicationBackfill</a> operation.</p> <note> <p>Images that have already been replicated are not affected, and replications that are already in progress continue to completion.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the replication backfill to stop. If you do not specify a registry, the default registry is assumed.</p>
            replication_backfill_id (str): <p>The ID of the replication backfill to stop.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.replication_backfill_invalid_status_exception.ReplicationBackfillInvalidStatusException: <p>The requested operation can't be performed on the replication backfill because it is not in a valid status for that operation. For example, you can't stop a replication backfill that has already reached a terminal status. Use the <a>DescribeReplicationBackfillResults</a> operation to check the current status before retrying.</p>
            capo_ecr.errors.replication_backfill_not_found_exception.ReplicationBackfillNotFoundException: <p>The specified replication backfill could not be found. Check the specified replication backfill ID and ensure that you are operating on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.stop_replication_backfill_request.StopReplicationBackfillRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.stop_replication_backfill_response.StopReplicationBackfillResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.stop_replication_backfill

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.stop_replication_backfill.async_stop_replication_backfill(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopReplicationBackfill")
        )
        input_: capo_ecr.types.stop_replication_backfill_request.StopReplicationBackfillRequest = {
            "replication_backfill_id": replication_backfill_id
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def tag_resource(
        self,
        resource_arn: "capo_ecr.types.arn.Arn",
        *,
        tags: "capo_ecr.types.tag_list.TagList",
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.tag_resource_response.TagResourceResponse":
        """<p>Adds specified tags to a resource with the specified ARN. Existing tags on a resource are not changed if they are not specified in the request parameters.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the the resource to which to add tags. Currently, the only supported resource is an Amazon ECR repository.</p>
            tags (list[capo_ecr.types.tag.Tag]): <p>The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.invalid_tag_parameter_exception.InvalidTagParameterException: <p>An invalid parameter has been specified. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.too_many_tags_exception.TooManyTagsException: <p>The list of tags on the repository is over the limit. The maximum number of tags that can be applied to a repository is 50.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.tag_resource

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_ecr.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_ecr.types.arn.Arn",
        *,
        tag_keys: "capo_ecr.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncECRClientConfig] = None,
    ) -> "capo_ecr.types.untag_resource_response.UntagResourceResponse":
        """<p>Deletes specified tags from a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource from which to remove tags. Currently, the only supported resource is an Amazon ECR repository.</p>
            tag_keys (list[str]): <p>The keys of the tags to be removed.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.invalid_tag_parameter_exception.InvalidTagParameterException: <p>An invalid parameter has been specified. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.too_many_tags_exception.TooManyTagsException: <p>The list of tags on the repository is over the limit. The maximum number of tags that can be applied to a repository is 50.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.untag_resource

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_ecr.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_image_storage_class(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        image_id: "capo_ecr.types.image_identifier.ImageIdentifier",
        target_storage_class: "capo_ecr.types.target_storage_class.TargetStorageClass",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.update_image_storage_class_response.UpdateImageStorageClassResponse":
        """<p>Transitions an image between storage classes. You can transition images from Amazon ECR standard storage class to Amazon ECR archival storage class for long-term storage, or restore archived images back to Amazon ECR standard.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry that contains the image to transition. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository that contains the image to transition.</p>
            target_storage_class (capo_ecr.types.target_storage_class.TargetStorageClass): <p>The target storage class for the image.</p>

        Raises:
            capo_ecr.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested does not exist in the specified repository.</p>
            capo_ecr.errors.image_storage_class_update_not_supported_exception.ImageStorageClassUpdateNotSupportedException: <p>The requested image storage class update is not supported.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To transition an image to Amazon ECR Archive
            This example transitions an image with a specific digest in the hello-repository repository to Amazon ECR Archive storage for long-term archival.

            >>> await client.update_image_storage_class(registry_id='724772093679', repository_name='hello-repository', image_id={'imageDigest': 'sha256:0b1a4e0c81c434fa7928e5c4a2651a521ebabc4ff200c65f7e25b99373efca3b'}, target_storage_class='ARCHIVE')
            To restore an archived image to Amazon ECR Standard
            This example restores an archived image with a specific digest back to Amazon ECR Standard storage.

            >>> await client.update_image_storage_class(registry_id='724772093679', repository_name='hello-repository', image_id={'imageDigest': 'sha256:0b1a4e0c81c434fa7928e5c4a2651a521ebabc4ff200c65f7e25b99373efca3b'}, target_storage_class='STANDARD')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.update_image_storage_class_request.UpdateImageStorageClassRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.update_image_storage_class_response.UpdateImageStorageClassResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.update_image_storage_class

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.update_image_storage_class.async_update_image_storage_class(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateImageStorageClass")
        )
        input_: capo_ecr.types.update_image_storage_class_request.UpdateImageStorageClassRequest = {
            "repository_name": repository_name,
            "image_id": image_id,
            "target_storage_class": target_storage_class,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_pull_through_cache_rule(
        self,
        ecr_repository_prefix: "capo_ecr.types.pull_through_cache_rule_repository_prefix.PullThroughCacheRuleRepositoryPrefix",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
        credential_arn: Optional["capo_ecr.types.credential_arn.CredentialArn"] = None,
        custom_role_arn: Optional[
            "capo_ecr.types.custom_role_arn.CustomRoleArn"
        ] = None,
        upstream_role_arn: Optional[
            "capo_ecr.types.custom_role_arn.CustomRoleArn"
        ] = None,
    ) -> "capo_ecr.types.update_pull_through_cache_rule_response.UpdatePullThroughCacheRuleResponse":
        """<p>Updates an existing pull through cache rule.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry associated with the pull through cache rule. If you do not specify a registry, the default registry is assumed.</p>
            ecr_repository_prefix (str): <p>The repository name prefix to use when caching images from the source registry.</p>
            credential_arn (str, optional): <p>The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that identifies the credentials to authenticate to the upstream registry. You can't use this parameter with the Amazon ECR Public Premium upstream registry.</p>
            custom_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role that Amazon ECR assumes to authenticate to the upstream registry. This role must be in the same account as the registry that you are configuring.</p> <p>For an Amazon ECR Public Premium upstream registry, specify this role together with <code>upstreamRoleArn</code>. If you specify neither role, Amazon ECR uses its service-linked role.</p>
            upstream_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role in the <code>aws</code> partition that Amazon ECR assumes through <code>customRoleArn</code> to authenticate to the Amazon ECR Public Premium upstream registry. You can use this parameter only for the Amazon ECR Public Premium upstream registry, and it requires <code>customRoleArn</code>. If you omit both <code>customRoleArn</code> and <code>upstreamRoleArn</code>, Amazon ECR uses its service-linked role.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.pull_through_cache_rule_not_found_exception.PullThroughCacheRuleNotFoundException: <p>The pull through cache rule was not found. Specify a valid pull through cache rule and try again.</p>
            capo_ecr.errors.secret_not_found_exception.SecretNotFoundException: <p>The ARN of the secret specified in the pull through cache rule was not found. Update the pull through cache rule with a valid secret ARN and try again.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.unable_to_access_secret_exception.UnableToAccessSecretException: <p>The secret is unable to be accessed. Verify the resource permissions for the secret and try again.</p>
            capo_ecr.errors.unable_to_decrypt_secret_value_exception.UnableToDecryptSecretValueException: <p>The secret is accessible but is unable to be decrypted. Verify the resource permisisons and try again.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.update_pull_through_cache_rule_request.UpdatePullThroughCacheRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.update_pull_through_cache_rule_response.UpdatePullThroughCacheRuleResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.update_pull_through_cache_rule

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.update_pull_through_cache_rule.async_update_pull_through_cache_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdatePullThroughCacheRule")
        )
        input_: capo_ecr.types.update_pull_through_cache_rule_request.UpdatePullThroughCacheRuleRequest = {
            "ecr_repository_prefix": ecr_repository_prefix
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if credential_arn is not None:
            input_["credential_arn"] = credential_arn
        if custom_role_arn is not None:
            input_["custom_role_arn"] = custom_role_arn
        if upstream_role_arn is not None:
            input_["upstream_role_arn"] = upstream_role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_repository_creation_template(
        self,
        prefix: "capo_ecr.types.prefix.Prefix",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        description: Optional[
            "capo_ecr.types.repository_template_description.RepositoryTemplateDescription"
        ] = None,
        encryption_configuration: Optional[
            "capo_ecr.types.encryption_configuration_for_repository_creation_template.EncryptionConfigurationForRepositoryCreationTemplate"
        ] = None,
        resource_tags: Optional["capo_ecr.types.tag_list.TagList"] = None,
        image_tag_mutability: Optional[
            "capo_ecr.types.image_tag_mutability.ImageTagMutability"
        ] = None,
        image_tag_mutability_exclusion_filters: Optional[
            "capo_ecr.types.image_tag_mutability_exclusion_filters.ImageTagMutabilityExclusionFilters"
        ] = None,
        repository_policy: Optional[
            "capo_ecr.types.repository_policy_text.RepositoryPolicyText"
        ] = None,
        lifecycle_policy: Optional[
            "capo_ecr.types.lifecycle_policy_text_for_repository_creation_template.LifecyclePolicyTextForRepositoryCreationTemplate"
        ] = None,
        applied_for: Optional[
            "capo_ecr.types.rct_applied_for_list.RCTAppliedForList"
        ] = None,
        custom_role_arn: Optional[
            "capo_ecr.types.custom_role_arn.CustomRoleArn"
        ] = None,
    ) -> "capo_ecr.types.update_repository_creation_template_response.UpdateRepositoryCreationTemplateResponse":
        """<p>Updates an existing repository creation template.</p>

        Args:
            prefix (str): <p>The repository namespace prefix that matches an existing repository creation template in the registry. All repositories created using this namespace prefix will have the settings defined in this template applied. For example, a prefix of <code>prod</code> would apply to all repositories beginning with <code>prod/</code>. This includes a repository named <code>prod/team1</code> as well as a repository named <code>prod/repository1</code>.</p> <p>To apply a template to all repositories in your registry that don't have an associated creation template, you can use <code>ROOT</code> as the prefix.</p>
            description (str, optional): <p>A description for the repository creation template.</p>
            resource_tags (list[capo_ecr.types.tag.Tag], optional): <p>The metadata to apply to the repository to help you categorize and organize. Each tag consists of a key and an optional value, both of which you define. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            image_tag_mutability (capo_ecr.types.image_tag_mutability.ImageTagMutability, optional): <p>Updates the tag mutability setting for the repository. If this parameter is omitted, the default setting of <code>MUTABLE</code> will be used which will allow image tags to be overwritten. If <code>IMMUTABLE</code> is specified, all image tags within the repository will be immutable which will prevent them from being overwritten.</p>
            image_tag_mutability_exclusion_filters (list[capo_ecr.types.image_tag_mutability_exclusion_filter.ImageTagMutabilityExclusionFilter], optional): <p>A list of filters that specify which image tags should be excluded from the repository creation template's image tag mutability setting.</p>
            repository_policy (str, optional): <p>Updates the repository policy created using the template. A repository policy is a permissions policy associated with a repository to control access permissions. </p>
            lifecycle_policy (str, optional): <p>Updates the lifecycle policy associated with the specified repository creation template.</p>
            applied_for (list[capo_ecr.types.rct_applied_for.RCTAppliedFor], optional): <p>Updates the list of enumerable strings representing the Amazon ECR repository creation scenarios that this template will apply towards. The supported scenarios are <code>PULL_THROUGH_CACHE</code>, <code>REPLICATION</code>, and <code>CREATE_ON_PUSH</code> </p>
            custom_role_arn (str, optional): <p>The ARN of the role to be assumed by Amazon ECR. This role must be in the same account as the registry that you are configuring. Amazon ECR will assume your supplied role when the customRoleArn is specified. When this field isn't specified, Amazon ECR will use the service-linked role for the repository creation template.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.template_not_found_exception.TemplateNotFoundException: <p>The specified repository creation template can't be found. Verify the registry ID and prefix and try again.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.update_repository_creation_template_request.UpdateRepositoryCreationTemplateRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.update_repository_creation_template_response.UpdateRepositoryCreationTemplateResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.update_repository_creation_template

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.update_repository_creation_template.async_update_repository_creation_template(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateRepositoryCreationTemplate")
        )
        input_: capo_ecr.types.update_repository_creation_template_request.UpdateRepositoryCreationTemplateRequest = {
            "prefix": prefix
        }
        if description is not None:
            input_["description"] = description
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if resource_tags is not None:
            input_["resource_tags"] = resource_tags
        if image_tag_mutability is not None:
            input_["image_tag_mutability"] = image_tag_mutability
        if image_tag_mutability_exclusion_filters is not None:
            input_["image_tag_mutability_exclusion_filters"] = (
                image_tag_mutability_exclusion_filters
            )
        if repository_policy is not None:
            input_["repository_policy"] = repository_policy
        if lifecycle_policy is not None:
            input_["lifecycle_policy"] = lifecycle_policy
        if applied_for is not None:
            input_["applied_for"] = applied_for
        if custom_role_arn is not None:
            input_["custom_role_arn"] = custom_role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def upload_layer_part(
        self,
        repository_name: "capo_ecr.types.repository_name.RepositoryName",
        *,
        upload_id: "capo_ecr.types.upload_id.UploadId",
        part_first_byte: "capo_ecr.types.part_size.PartSize",
        part_last_byte: "capo_ecr.types.part_size.PartSize",
        layer_part_blob: "capo_ecr.types.layer_part_blob.LayerPartBlob",
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.upload_layer_part_response.UploadLayerPartResponse":
        """<p>Uploads an image layer part to Amazon ECR.</p> <p>When an image is pushed, each new image layer is uploaded in parts. The maximum size of each image layer part can be 20971520 bytes (or about 20MB). The UploadLayerPart API is called once per each new image layer part.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID associated with the registry to which you are uploading layer parts. If you do not specify a registry, the default registry is assumed.</p>
            repository_name (str): <p>The name of the repository to which you are uploading layer parts.</p>
            upload_id (str): <p>The upload ID from a previous <a>InitiateLayerUpload</a> operation to associate with the layer part upload.</p>
            part_first_byte (int): <p>The position of the first byte of the layer part witin the overall image layer.</p>
            part_last_byte (int): <p>The position of the last byte of the layer part within the overall image layer.</p>
            layer_part_blob (bytes): <p>The base64-encoded layer part payload.</p>

        Raises:
            capo_ecr.errors.invalid_layer_part_exception.InvalidLayerPartException: <p>The layer part size is not valid, or the first byte specified is not consecutive to the last byte of a previous layer part upload.</p>
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.kms_exception.KmsException: <p>The operation failed due to a KMS exception.</p>
            capo_ecr.errors.limit_exceeded_exception.LimitExceededException: <p>The operation did not succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/userguide/service-quotas.html">Amazon ECR service quotas</a> in the Amazon Elastic Container Registry User Guide.</p>
            capo_ecr.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository could not be found. Check the spelling of the specified repository and ensure that you are performing operations on the correct registry.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.upload_not_found_exception.UploadNotFoundException: <p>The upload could not be found, or the specified upload ID is not valid for this repository.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.upload_layer_part_request.UploadLayerPartRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.upload_layer_part_response.UploadLayerPartResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.upload_layer_part

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.upload_layer_part.async_upload_layer_part(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UploadLayerPart")
        )
        input_: capo_ecr.types.upload_layer_part_request.UploadLayerPartRequest = {
            "repository_name": repository_name,
            "upload_id": upload_id,
            "part_first_byte": part_first_byte,
            "part_last_byte": part_last_byte,
            "layer_part_blob": layer_part_blob,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def validate_pull_through_cache_rule(
        self,
        ecr_repository_prefix: "capo_ecr.types.pull_through_cache_rule_repository_prefix.PullThroughCacheRuleRepositoryPrefix",
        *,
        config_overrides: Optional[AsyncECRClientConfig] = None,
        registry_id: Optional["capo_ecr.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr.types.validate_pull_through_cache_rule_response.ValidatePullThroughCacheRuleResponse":
        """<p>Validates an existing pull through cache rule for an upstream registry that requires authentication. This will retrieve the contents of the Amazon Web Services Secrets Manager secret, verify the syntax, and then validate that authentication to the upstream registry is successful.</p>

        Args:
            ecr_repository_prefix (str): <p>The repository name prefix associated with the pull through cache rule.</p>
            registry_id (str, optional): <p>The registry ID associated with the pull through cache rule. If you do not specify a registry, the default registry is assumed.</p>

        Raises:
            capo_ecr.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr.errors.pull_through_cache_rule_not_found_exception.PullThroughCacheRuleNotFoundException: <p>The pull through cache rule was not found. Specify a valid pull through cache rule and try again.</p>
            capo_ecr.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue.</p>
            capo_ecr.errors.validation_exception.ValidationException: <p>There was an exception validating this request.</p>
            capo_ecr.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr.types.validate_pull_through_cache_rule_request.ValidatePullThroughCacheRuleRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr.types.validate_pull_through_cache_rule_response.ValidatePullThroughCacheRuleResponse"
        ]:
            import capo_ecr._operations.amazon_ec2_container_registry_v20150921.validate_pull_through_cache_rule

            (
                output,
                http_response,
            ) = await capo_ecr._operations.amazon_ec2_container_registry_v20150921.validate_pull_through_cache_rule.async_validate_pull_through_cache_rule(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ValidatePullThroughCacheRule")
        )
        input_: capo_ecr.types.validate_pull_through_cache_rule_request.ValidatePullThroughCacheRuleRequest = {
            "ecr_repository_prefix": ecr_repository_prefix
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id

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
