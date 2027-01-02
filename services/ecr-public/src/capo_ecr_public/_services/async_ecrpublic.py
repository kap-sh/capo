"""Generated from Smithy shape ``com.amazonaws.ecrpublic#SpencerFrontendService``."""

import random
import time
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_ecr_public._auth._signers
import capo_ecr_public._auth._sigv4
from capo_ecr_public._async import anysleep
from capo_ecr_public._auth._identity import Credentials
from capo_ecr_public._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_ecr_public._auth._zapros_handler import AuthMiddleware
from capo_ecr_public._pagination import resolve_path as _resolve_path
from capo_ecr_public._services._aws_config import aaws_config
from capo_ecr_public._services._pipeline import (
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
from capo_ecr_public._waiters import path_matches
from capo_ecr_public.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_ecr_public.types.arn
    import capo_ecr_public.types.associate_repositories_request
    import capo_ecr_public.types.associate_repositories_response
    import capo_ecr_public.types.batch_check_layer_availability_request
    import capo_ecr_public.types.batch_check_layer_availability_response
    import capo_ecr_public.types.batch_delete_image_request
    import capo_ecr_public.types.batch_delete_image_response
    import capo_ecr_public.types.batched_operation_layer_digest_list
    import capo_ecr_public.types.complete_layer_upload_request
    import capo_ecr_public.types.complete_layer_upload_response
    import capo_ecr_public.types.create_premium_repository_request
    import capo_ecr_public.types.create_premium_repository_response
    import capo_ecr_public.types.create_repository_request
    import capo_ecr_public.types.create_repository_response
    import capo_ecr_public.types.delete_premium_repository_policy_request
    import capo_ecr_public.types.delete_premium_repository_policy_response
    import capo_ecr_public.types.delete_premium_repository_request
    import capo_ecr_public.types.delete_premium_repository_response
    import capo_ecr_public.types.delete_repository_policy_request
    import capo_ecr_public.types.delete_repository_policy_response
    import capo_ecr_public.types.delete_repository_request
    import capo_ecr_public.types.delete_repository_response
    import capo_ecr_public.types.deprecation_period_days
    import capo_ecr_public.types.describe_entitled_image_tags_request
    import capo_ecr_public.types.describe_entitled_image_tags_response
    import capo_ecr_public.types.describe_entitled_images_request
    import capo_ecr_public.types.describe_entitled_images_response
    import capo_ecr_public.types.describe_entitled_repositories_request
    import capo_ecr_public.types.describe_entitled_repositories_response
    import capo_ecr_public.types.describe_image_scan_findings_request
    import capo_ecr_public.types.describe_image_scan_findings_response
    import capo_ecr_public.types.describe_image_tags_request
    import capo_ecr_public.types.describe_image_tags_response
    import capo_ecr_public.types.describe_images_request
    import capo_ecr_public.types.describe_images_response
    import capo_ecr_public.types.describe_premium_repositories_request
    import capo_ecr_public.types.describe_premium_repositories_response
    import capo_ecr_public.types.describe_registries_request
    import capo_ecr_public.types.describe_registries_response
    import capo_ecr_public.types.describe_repositories_request
    import capo_ecr_public.types.describe_repositories_response
    import capo_ecr_public.types.disassociate_repositories_request
    import capo_ecr_public.types.disassociate_repositories_response
    import capo_ecr_public.types.entitled_image_detail
    import capo_ecr_public.types.entitled_image_tag_detail
    import capo_ecr_public.types.entitled_repository
    import capo_ecr_public.types.force_flag
    import capo_ecr_public.types.get_authorization_token_request
    import capo_ecr_public.types.get_authorization_token_response
    import capo_ecr_public.types.get_download_url_for_publisher_report_request
    import capo_ecr_public.types.get_download_url_for_publisher_report_response
    import capo_ecr_public.types.get_premium_repository_catalog_data_request
    import capo_ecr_public.types.get_premium_repository_catalog_data_response
    import capo_ecr_public.types.get_premium_repository_policy_request
    import capo_ecr_public.types.get_premium_repository_policy_response
    import capo_ecr_public.types.get_registry_catalog_data_request
    import capo_ecr_public.types.get_registry_catalog_data_response
    import capo_ecr_public.types.get_repository_catalog_data_request
    import capo_ecr_public.types.get_repository_catalog_data_response
    import capo_ecr_public.types.get_repository_policy_request
    import capo_ecr_public.types.get_repository_policy_response
    import capo_ecr_public.types.hundred_max_results
    import capo_ecr_public.types.image_detail
    import capo_ecr_public.types.image_digest
    import capo_ecr_public.types.image_identifier
    import capo_ecr_public.types.image_identifier_list
    import capo_ecr_public.types.image_manifest
    import capo_ecr_public.types.image_scan_finding
    import capo_ecr_public.types.image_status
    import capo_ecr_public.types.image_tag
    import capo_ecr_public.types.image_tag_detail
    import capo_ecr_public.types.initiate_layer_upload_request
    import capo_ecr_public.types.initiate_layer_upload_response
    import capo_ecr_public.types.layer_digest_list
    import capo_ecr_public.types.layer_part_blob
    import capo_ecr_public.types.list_publisher_reports_request
    import capo_ecr_public.types.list_publisher_reports_response
    import capo_ecr_public.types.list_tags_for_resource_request
    import capo_ecr_public.types.list_tags_for_resource_response
    import capo_ecr_public.types.logo_image_blob
    import capo_ecr_public.types.marketplace_product_id_list
    import capo_ecr_public.types.max_results
    import capo_ecr_public.types.media_type
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.part_size
    import capo_ecr_public.types.premium_repository
    import capo_ecr_public.types.publisher_report
    import capo_ecr_public.types.publisher_report_granularity
    import capo_ecr_public.types.publisher_report_id
    import capo_ecr_public.types.publisher_report_type
    import capo_ecr_public.types.put_image_request
    import capo_ecr_public.types.put_image_response
    import capo_ecr_public.types.put_premium_repository_catalog_data_request
    import capo_ecr_public.types.put_premium_repository_catalog_data_response
    import capo_ecr_public.types.put_premium_repository_products_request
    import capo_ecr_public.types.put_premium_repository_products_response
    import capo_ecr_public.types.put_registry_catalog_data_request
    import capo_ecr_public.types.put_registry_catalog_data_response
    import capo_ecr_public.types.put_repository_catalog_data_request
    import capo_ecr_public.types.put_repository_catalog_data_response
    import capo_ecr_public.types.registry
    import capo_ecr_public.types.registry_alias_name
    import capo_ecr_public.types.registry_description
    import capo_ecr_public.types.registry_display_name
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.registry_id_or_alias
    import capo_ecr_public.types.repository
    import capo_ecr_public.types.repository_catalog_data_input
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_name_list
    import capo_ecr_public.types.repository_policy_text
    import capo_ecr_public.types.repository_state
    import capo_ecr_public.types.repository_type
    import capo_ecr_public.types.set_image_status_request
    import capo_ecr_public.types.set_image_status_response
    import capo_ecr_public.types.set_premium_repository_policy_request
    import capo_ecr_public.types.set_premium_repository_policy_response
    import capo_ecr_public.types.set_repository_policy_request
    import capo_ecr_public.types.set_repository_policy_response
    import capo_ecr_public.types.set_repository_state_request
    import capo_ecr_public.types.set_repository_state_response
    import capo_ecr_public.types.tag_key_list
    import capo_ecr_public.types.tag_list
    import capo_ecr_public.types.tag_resource_request
    import capo_ecr_public.types.tag_resource_response
    import capo_ecr_public.types.untag_resource_request
    import capo_ecr_public.types.untag_resource_response
    import capo_ecr_public.types.upload_id
    import capo_ecr_public.types.upload_layer_part_request
    import capo_ecr_public.types.upload_layer_part_response


class AsyncECRPUBLICClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncECRPUBLICClient:
    """A client for the ``ECRPUBLIC`` service.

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
        self._config = AsyncECRPUBLICClientConfig(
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
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncECRPUBLICClientConfig = config_overrides or {}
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

    async def associate_repositories(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        repository_type: "capo_ecr_public.types.repository_type.RepositoryType",
        associated_repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        associated_repository_type: "capo_ecr_public.types.repository_type.RepositoryType",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.associate_repositories_response.AssociateRepositoriesResponse":
        """<p>Associates a repository with another repository of a different type in the same public registry, so that the Amazon ECR Public Gallery shows them side by side. One repository must be <code>FREE</code> and the other must be <code>PREMIUM</code>. Both repositories must already exist, and each repository can have at most one associated repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repositories to associate. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the source repository.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType): <p>The type of the source repository. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>
            associated_repository_name (str): <p>The name of the repository to associate with the source repository.</p>
            associated_repository_type (capo_ecr_public.types.repository_type.RepositoryType): <p>The type of the repository to associate with the source repository. This must be different from the type of the source repository. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>

        Raises:
            capo_ecr_public.errors.association_already_exists_exception.AssociationAlreadyExistsException: <p>One of the specified repositories is already associated with another repository. A repository can have only one associated repository. Use <code>DisassociateRepositories</code> to remove the existing association, then try again.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To associate a free repository with a premium repository
            This example associates the free repository my-free-repository with the premium repository my-premium-repository in your default registry.

            >>> await client.associate_repositories(repository_name='my-premium-repository', repository_type='PREMIUM', associated_repository_name='my-free-repository', associated_repository_type='FREE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.associate_repositories_request.AssociateRepositoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.associate_repositories_response.AssociateRepositoriesResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.associate_repositories

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.associate_repositories.async_associate_repositories(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateRepositories")
        )
        input_: capo_ecr_public.types.associate_repositories_request.AssociateRepositoriesRequest = {
            "repository_name": repository_name,
            "repository_type": repository_type,
            "associated_repository_name": associated_repository_name,
            "associated_repository_type": associated_repository_type,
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

    async def batch_check_layer_availability(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        layer_digests: "capo_ecr_public.types.batched_operation_layer_digest_list.BatchedOperationLayerDigestList",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional[
            "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
        ] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
    ) -> "capo_ecr_public.types.batch_check_layer_availability_response.BatchCheckLayerAvailabilityResponse":
        """<p>Checks the availability of one or more image layers that are within a repository in a public registry. When an image is pushed to a repository, each image layer is checked to verify if it has been uploaded before. If it has been uploaded, then the image layer is skipped.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID, or registry alias, associated with the public registry that contains the image layers to check. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository that's associated with the image layers to check.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>
            layer_digests (list[str]): <p>The digests of the image layers to check.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.registry_not_found_exception.RegistryNotFoundException: <p>The registry doesn't exist.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.batch_check_layer_availability_request.BatchCheckLayerAvailabilityRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.batch_check_layer_availability_response.BatchCheckLayerAvailabilityResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.batch_check_layer_availability

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.batch_check_layer_availability.async_batch_check_layer_availability(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchCheckLayerAvailability")
        )
        input_: capo_ecr_public.types.batch_check_layer_availability_request.BatchCheckLayerAvailabilityRequest = {
            "repository_name": repository_name,
            "layer_digests": layer_digests,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_type is not None:
            input_["repository_type"] = repository_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_delete_image(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        image_ids: "capo_ecr_public.types.image_identifier_list.ImageIdentifierList",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional[
            "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
        ] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
    ) -> "capo_ecr_public.types.batch_delete_image_response.BatchDeleteImageResponse":
        """<p>Deletes a list of specified images that are within a repository in a public registry. Images are specified with either an <code>imageTag</code> or <code>imageDigest</code>.</p> <p>You can remove a tag from an image by specifying the image's tag in your request. When you remove the last tag from an image, the image is deleted from your repository.</p> <p>You can completely delete an image (and all of its tags) by specifying the digest of the image in your request.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID, or registry alias, that's associated with the registry that contains the image to delete. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The repository in a public registry that contains the image to delete.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>
            image_ids (list[capo_ecr_public.types.image_identifier.ImageIdentifier]): <p>A list of image ID references that correspond to images to delete. The format of the <code>imageIds</code> reference is <code>imageTag=tag</code> or <code>imageDigest=digest</code>.</p>

        Raises:
            capo_ecr_public.errors.deletion_not_allowed_exception.DeletionNotAllowedException: <p>You can't delete this image directly because the premium repository is no longer in the <code>DRAFT</code> state. To remove the image, use <code>SetImageStatus</code> to deprecate it.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.batch_delete_image_request.BatchDeleteImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.batch_delete_image_response.BatchDeleteImageResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.batch_delete_image

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.batch_delete_image.async_batch_delete_image(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchDeleteImage")
        )
        input_: capo_ecr_public.types.batch_delete_image_request.BatchDeleteImageRequest = {
            "repository_name": repository_name,
            "image_ids": image_ids,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_type is not None:
            input_["repository_type"] = repository_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def complete_layer_upload(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        upload_id: "capo_ecr_public.types.upload_id.UploadId",
        layer_digests: "capo_ecr_public.types.layer_digest_list.LayerDigestList",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional[
            "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
        ] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
    ) -> "capo_ecr_public.types.complete_layer_upload_response.CompleteLayerUploadResponse":
        """<p>Informs Amazon ECR that the image layer upload is complete for a specified public registry, repository name, and upload ID. You can optionally provide a <code>sha256</code> digest of the image layer for data validation purposes.</p> <p>When an image is pushed, the CompleteLayerUpload API is called once for each new image layer to verify that the upload is complete.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID, or registry alias, associated with the registry where layers are uploaded. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository in a public registry to associate with the image layer.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>
            upload_id (str): <p>The upload ID from a previous <code>InitiateLayerUpload</code> operation to associate with the image layer.</p>
            layer_digests (list[str]): <p>The <code>sha256</code> digest of the image layer.</p>

        Raises:
            capo_ecr_public.errors.empty_upload_exception.EmptyUploadException: <p>The specified layer upload doesn't contain any layer parts.</p>
            capo_ecr_public.errors.invalid_layer_exception.InvalidLayerException: <p>The layer digest calculation performed by Amazon ECR when the image layer doesn't match the digest specified.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.layer_already_exists_exception.LayerAlreadyExistsException: <p>The image layer already exists in the associated repository.</p>
            capo_ecr_public.errors.layer_part_too_small_exception.LayerPartTooSmallException: <p>Layer parts must be at least 5 MiB in size.</p>
            capo_ecr_public.errors.registry_not_found_exception.RegistryNotFoundException: <p>The registry doesn't exist.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.upload_not_found_exception.UploadNotFoundException: <p>The upload can't be found, or the specified upload ID isn't valid for this repository.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.complete_layer_upload_request.CompleteLayerUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.complete_layer_upload_response.CompleteLayerUploadResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.complete_layer_upload

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.complete_layer_upload.async_complete_layer_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CompleteLayerUpload")
        )
        input_: capo_ecr_public.types.complete_layer_upload_request.CompleteLayerUploadRequest = {
            "repository_name": repository_name,
            "upload_id": upload_id,
            "layer_digests": layer_digests,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_type is not None:
            input_["repository_type"] = repository_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_premium_repository(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        marketplace_products: "capo_ecr_public.types.marketplace_product_id_list.MarketplaceProductIdList",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        catalog_data: Optional[
            "capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput"
        ] = None,
        tags: Optional["capo_ecr_public.types.tag_list.TagList"] = None,
    ) -> "capo_ecr_public.types.create_premium_repository_response.CreatePremiumRepositoryResponse":
        """<p>Creates a premium repository in a public registry for paid content that's sold through Amazon Web Services Marketplace. Your registry must be verified and have an approved custom registry alias; otherwise, the request fails with <code>ValidationException</code>. The repository starts in the <code>DRAFT</code> state, and you make it available with <code>SetRepositoryState</code>.</p>

        Args:
            repository_name (str): <p>The name to use for the premium repository. You can specify the name on its own (for example <code>nginx-web-app</code>) or prepend a namespace to group the repository into a category (for example <code>project-a/nginx-web-app</code>). You can give a premium repository the same name as a free repository in the same registry.</p>
            catalog_data (capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput, optional): <p>The details about the premium repository that are publicly visible in the Amazon ECR Public Gallery. A premium repository is listed in the Amazon ECR Public Gallery when it's <code>AVAILABLE</code> and at least one of its Amazon Web Services Marketplace products is public.</p>
            marketplace_products (list[str]): <p>The list of Amazon Web Services Marketplace product IDs for the premium repository. You can specify from one to five product IDs. Your account must own each product, and each product must have an Amazon ECR Public Premium delivery option. You can't specify the same product ID more than once.</p>
            tags (list[capo_ecr_public.types.tag.Tag], optional): <p>The metadata that you apply to the premium repository to help categorize and organize your repositories. Each tag consists of a key and an optional value. You define both of them. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.invalid_tag_parameter_exception.InvalidTagParameterException: <p>An invalid parameter has been specified. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_already_exists_exception.RepositoryAlreadyExistsException: <p>The specified repository already exists in the specified registry. Choose a different repository name, or use the existing repository.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.too_many_tags_exception.TooManyTagsException: <p>The list of tags on the repository is over the limit. A repository can have up to 50 tags. Remove tags with <code>UntagResource</code>, or specify fewer tags, then try again.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.validation_exception.ValidationException: <p>There was an error validating the request. Check the request parameters and try again.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To create a premium repository
            This example creates a premium repository called my-premium-repository and links it to one AWS Marketplace product. The new repository starts in the DRAFT state.

            >>> await client.create_premium_repository(repository_name='my-premium-repository', marketplace_products=['prod-ad8EXAMPLE651'], catalog_data={'description': 'Hardened base image with premium support', 'architectures': ['x86-64', 'ARM 64'], 'operatingSystems': ['Linux'], 'categories': ['BASE_IMAGES', 'SECURITY']})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.create_premium_repository_request.CreatePremiumRepositoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.create_premium_repository_response.CreatePremiumRepositoryResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.create_premium_repository

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.create_premium_repository.async_create_premium_repository(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePremiumRepository")
        )
        input_: capo_ecr_public.types.create_premium_repository_request.CreatePremiumRepositoryRequest = {
            "repository_name": repository_name,
            "marketplace_products": marketplace_products,
        }
        if catalog_data is not None:
            input_["catalog_data"] = catalog_data
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_repository(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        catalog_data: Optional[
            "capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput"
        ] = None,
        tags: Optional["capo_ecr_public.types.tag_list.TagList"] = None,
    ) -> "capo_ecr_public.types.create_repository_response.CreateRepositoryResponse":
        """<p>Creates a repository in a public registry. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-repositories.html">Public repositories</a> in the <i>Amazon Elastic Container Registry Public User Guide</i>.</p>

        Args:
            repository_name (str): <p>The name to use for the repository. This appears publicly in the Amazon ECR Public Gallery. The repository name can be specified on its own (for example <code>nginx-web-app</code>) or prepended with a namespace to group the repository into a category (for example <code>project-a/nginx-web-app</code>).</p>
            catalog_data (capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput, optional): <p>The details about the repository that are publicly visible in the Amazon ECR Public Gallery.</p>
            tags (list[capo_ecr_public.types.tag.Tag], optional): <p>The metadata that you apply to each repository to help categorize and organize your repositories. Each tag consists of a key and an optional value. You define both of them. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.invalid_tag_parameter_exception.InvalidTagParameterException: <p>An invalid parameter has been specified. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_already_exists_exception.RepositoryAlreadyExistsException: <p>The specified repository already exists in the specified registry. Choose a different repository name, or use the existing repository.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.too_many_tags_exception.TooManyTagsException: <p>The list of tags on the repository is over the limit. A repository can have up to 50 tags. Remove tags with <code>UntagResource</code>, or specify fewer tags, then try again.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.create_repository_request.CreateRepositoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.create_repository_response.CreateRepositoryResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.create_repository

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.create_repository.async_create_repository(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateRepository")
        )
        input_: capo_ecr_public.types.create_repository_request.CreateRepositoryRequest = {
            "repository_name": repository_name
        }
        if catalog_data is not None:
            input_["catalog_data"] = catalog_data
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_premium_repository(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.delete_premium_repository_response.DeletePremiumRepositoryResponse":
        """<p>Deletes a premium repository in a public registry. The repository must be empty before you can delete it. While the repository is in the <code>DRAFT</code> state, you can remove images with <code>BatchDeleteImage</code>; after it leaves the <code>DRAFT</code> state, deprecate images with <code>SetImageStatus</code>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository to delete. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the premium repository to delete.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_empty_exception.RepositoryNotEmptyException: <p>The specified repository contains images. Remove the images from the repository, then try again. For a free repository, you can also delete the repository and its images with the <code>force</code> parameter of <code>DeleteRepository</code>. <code>DeletePremiumRepository</code> doesn't support <code>force</code>.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete an empty premium repository
            This example deletes the empty premium repository my-premium-repository in your default registry.

            >>> await client.delete_premium_repository(repository_name='my-premium-repository')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.delete_premium_repository_request.DeletePremiumRepositoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.delete_premium_repository_response.DeletePremiumRepositoryResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.delete_premium_repository

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.delete_premium_repository.async_delete_premium_repository(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePremiumRepository")
        )
        input_: capo_ecr_public.types.delete_premium_repository_request.DeletePremiumRepositoryRequest = {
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

    async def delete_premium_repository_policy(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.delete_premium_repository_policy_response.DeletePremiumRepositoryPolicyResponse":
        """<p>Deletes the repository policy that's associated with the specified premium repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository policy to delete. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the premium repository that's associated with the repository policy to delete.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.repository_policy_not_found_exception.RepositoryPolicyNotFoundException: <p>The specified repository and registry combination doesn't have an associated repository policy. Use <code>SetRepositoryPolicy</code> or <code>SetPremiumRepositoryPolicy</code> to set a policy on the repository.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete the policy of a premium repository
            This example deletes the repository policy of the premium repository my-premium-repository. The response returns the policy that was deleted.

            >>> await client.delete_premium_repository_policy(repository_name='my-premium-repository')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.delete_premium_repository_policy_request.DeletePremiumRepositoryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.delete_premium_repository_policy_response.DeletePremiumRepositoryPolicyResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.delete_premium_repository_policy

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.delete_premium_repository_policy.async_delete_premium_repository_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePremiumRepositoryPolicy")
        )
        input_: capo_ecr_public.types.delete_premium_repository_policy_request.DeletePremiumRepositoryPolicyRequest = {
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

    async def delete_repository(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        force: Optional["capo_ecr_public.types.force_flag.ForceFlag"] = None,
    ) -> "capo_ecr_public.types.delete_repository_response.DeleteRepositoryResponse":
        """<p>Deletes a repository in a public registry. If the repository contains images, you must either manually delete all images in the repository or use the <code>force</code> option. This option deletes all images on your behalf before deleting the repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repository to delete. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository to delete.</p>
            force (bool, optional): <p> The force option can be used to delete a repository that contains images. If the force option is not used, the repository must be empty prior to deletion.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_empty_exception.RepositoryNotEmptyException: <p>The specified repository contains images. Remove the images from the repository, then try again. For a free repository, you can also delete the repository and its images with the <code>force</code> parameter of <code>DeleteRepository</code>. <code>DeletePremiumRepository</code> doesn't support <code>force</code>.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.delete_repository_request.DeleteRepositoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.delete_repository_response.DeleteRepositoryResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.delete_repository

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.delete_repository.async_delete_repository(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRepository")
        )
        input_: capo_ecr_public.types.delete_repository_request.DeleteRepositoryRequest = {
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

    async def delete_repository_policy(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.delete_repository_policy_response.DeleteRepositoryPolicyResponse":
        """<p>Deletes the repository policy that's associated with the specified repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repository policy to delete. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository that's associated with the repository policy to delete.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.repository_policy_not_found_exception.RepositoryPolicyNotFoundException: <p>The specified repository and registry combination doesn't have an associated repository policy. Use <code>SetRepositoryPolicy</code> or <code>SetPremiumRepositoryPolicy</code> to set a policy on the repository.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.delete_repository_policy_request.DeleteRepositoryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.delete_repository_policy_response.DeleteRepositoryPolicyResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.delete_repository_policy

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.delete_repository_policy.async_delete_repository_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRepositoryPolicy")
        )
        input_: capo_ecr_public.types.delete_repository_policy_request.DeleteRepositoryPolicyRequest = {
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

    async def describe_entitled_images(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        registry_alias: "capo_ecr_public.types.registry_alias_name.RegistryAliasName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        image_ids: Optional[
            "capo_ecr_public.types.image_identifier_list.ImageIdentifierList"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr_public.types.describe_entitled_images_response.DescribeEntitledImagesResponse":
        """<p>Returns metadata about the images in a premium repository that you're entitled to through an Amazon Web Services Marketplace purchase.</p>

        Args:
            repository_name (str): <p>The name of the premium repository that contains the images to describe.</p>
            registry_alias (str): <p>The registry alias of the publisher that owns the premium repository. The alias is the first part of the premium repository URI.</p>
            image_ids (list[capo_ecr_public.types.image_identifier.ImageIdentifier], optional): <p>The list of image IDs for the requested premium repository. If you specify images with <code>imageIds</code>, you can't use <code>maxResults</code> or <code>nextToken</code>.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeEntitledImages</code> request where you used <code>maxResults</code> and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of results that <code>DescribeEntitledImages</code> returns in paginated output. When you use this parameter, <code>DescribeEntitledImages</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>DescribeEntitledImages</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 1000. If you don't use this parameter, <code>DescribeEntitledImages</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>

        Raises:
            capo_ecr_public.errors.entitlement_not_found_exception.EntitlementNotFoundException: <p>You don't have an active Amazon Web Services Marketplace entitlement for the specified premium repository, the repository doesn't exist, or the repository isn't available yet. Check the registry alias and repository name, and use <code>DescribeEntitledRepositories</code> to list the premium repositories that you're entitled to.</p>
            capo_ecr_public.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested doesn't exist in the specified repository. Check the image tag or digest. To list the images in a repository, use <code>DescribeImages</code> or <code>DescribeImageTags</code>, or for a premium repository that you're entitled to, <code>DescribeEntitledImages</code> or <code>DescribeEntitledImageTags</code>.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To describe the images in an entitled premium repository
            This example describes the images in the premium repository my-premium-repository, which you're entitled to through an AWS Marketplace purchase.

            >>> await client.describe_entitled_images(registry_alias='example-alias', repository_name='my-premium-repository')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.describe_entitled_images_request.DescribeEntitledImagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.describe_entitled_images_response.DescribeEntitledImagesResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.describe_entitled_images

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.describe_entitled_images.async_describe_entitled_images(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEntitledImages")
        )
        input_: capo_ecr_public.types.describe_entitled_images_request.DescribeEntitledImagesRequest = {
            "repository_name": repository_name,
            "registry_alias": registry_alias,
        }
        if image_ids is not None:
            input_["image_ids"] = image_ids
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

    async def iter_describe_entitled_images(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        registry_alias: "capo_ecr_public.types.registry_alias_name.RegistryAliasName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        image_ids: Optional[
            "capo_ecr_public.types.image_identifier_list.ImageIdentifierList"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> (
        "AsyncIterator[capo_ecr_public.types.entitled_image_detail.EntitledImageDetail]"
    ):
        _token = next_token
        while True:
            _response = await self.describe_entitled_images(
                config_overrides=config_overrides,
                repository_name=repository_name,
                registry_alias=registry_alias,
                image_ids=image_ids,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("image_details",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_entitled_image_tags(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        registry_alias: "capo_ecr_public.types.registry_alias_name.RegistryAliasName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr_public.types.describe_entitled_image_tags_response.DescribeEntitledImageTagsResponse":
        """<p>Returns the image tag details for a premium repository that you're entitled to through an Amazon Web Services Marketplace purchase.</p>

        Args:
            repository_name (str): <p>The name of the premium repository that contains the image tags to describe.</p>
            registry_alias (str): <p>The registry alias of the publisher that owns the premium repository. The alias is the first part of the premium repository URI.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeEntitledImageTags</code> request where you used <code>maxResults</code> and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of results that <code>DescribeEntitledImageTags</code> returns in paginated output. When you use this parameter, <code>DescribeEntitledImageTags</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>DescribeEntitledImageTags</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 1000. If you don't use this parameter, <code>DescribeEntitledImageTags</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>

        Raises:
            capo_ecr_public.errors.entitlement_not_found_exception.EntitlementNotFoundException: <p>You don't have an active Amazon Web Services Marketplace entitlement for the specified premium repository, the repository doesn't exist, or the repository isn't available yet. Check the registry alias and repository name, and use <code>DescribeEntitledRepositories</code> to list the premium repositories that you're entitled to.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To describe the image tags in an entitled premium repository
            This example describes the image tags in the premium repository my-premium-repository, which you're entitled to through an AWS Marketplace purchase.

            >>> await client.describe_entitled_image_tags(registry_alias='example-alias', repository_name='my-premium-repository')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.describe_entitled_image_tags_request.DescribeEntitledImageTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.describe_entitled_image_tags_response.DescribeEntitledImageTagsResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.describe_entitled_image_tags

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.describe_entitled_image_tags.async_describe_entitled_image_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEntitledImageTags")
        )
        input_: capo_ecr_public.types.describe_entitled_image_tags_request.DescribeEntitledImageTagsRequest = {
            "repository_name": repository_name,
            "registry_alias": registry_alias,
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

    async def iter_describe_entitled_image_tags(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        registry_alias: "capo_ecr_public.types.registry_alias_name.RegistryAliasName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr_public.types.entitled_image_tag_detail.EntitledImageTagDetail]":
        _token = next_token
        while True:
            _response = await self.describe_entitled_image_tags(
                config_overrides=config_overrides,
                repository_name=repository_name,
                registry_alias=registry_alias,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("image_tag_details",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_entitled_repositories(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr_public.types.describe_entitled_repositories_response.DescribeEntitledRepositoriesResponse":
        """<p>Returns the premium repositories that you're entitled to through your active Amazon Web Services Marketplace purchases. Amazon ECR looks up your purchases by calling the Amazon Web Services Marketplace <code>SearchAgreements</code> operation on your behalf, so you need permission for the <code>aws-marketplace:SearchAgreements</code> action in addition to <code>ecr-public:DescribeEntitledRepositories</code>.</p>

        Args:
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeEntitledRepositories</code> request. Pagination continues from the end of the previous results. A <code>nextToken</code> is valid only for the account that received it. If the request fails with <code>InvalidParameterException</code> because the token no longer matches, start again without a <code>nextToken</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of results that <code>DescribeEntitledRepositories</code> returns in paginated output. You can specify a value between 1 and 1000. If you don't use this parameter, <code>DescribeEntitledRepositories</code> returns up to 100 results. A page can contain fewer than <code>maxResults</code> results, or none, and still return a <code>nextToken</code>. Keep sending requests until <code>nextToken</code> is <code>null</code>.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the premium repositories you're entitled to
            This example lists the premium repositories that you're entitled to through active AWS Marketplace purchases.

            >>> await client.describe_entitled_repositories()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.describe_entitled_repositories_request.DescribeEntitledRepositoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.describe_entitled_repositories_response.DescribeEntitledRepositoriesResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.describe_entitled_repositories

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.describe_entitled_repositories.async_describe_entitled_repositories(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEntitledRepositories")
        )
        input_: capo_ecr_public.types.describe_entitled_repositories_request.DescribeEntitledRepositoriesRequest = {}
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

    async def iter_describe_entitled_repositories(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr_public.types.entitled_repository.EntitledRepository]":
        _token = next_token
        while True:
            _response = await self.describe_entitled_repositories(
                config_overrides=config_overrides,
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

    async def describe_images(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
        image_ids: Optional[
            "capo_ecr_public.types.image_identifier_list.ImageIdentifierList"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr_public.types.describe_images_response.DescribeImagesResponse":
        """<p>Returns metadata that's related to the images in a repository in a public registry.</p> <note> <p>Beginning with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the <code>docker images</code> command shows the uncompressed image size. Therefore, it might return a larger image size than the image sizes that are returned by <code>DescribeImages</code>.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repository where images are described. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The repository that contains the images to describe.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>
            image_ids (list[capo_ecr_public.types.image_identifier.ImageIdentifier], optional): <p>The list of image IDs for the requested repository.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeImages</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>. If you specify images with <code>imageIds</code>, you can't use this option.</p>
            max_results (int, optional): <p>The maximum number of repository results that's returned by <code>DescribeImages</code> in paginated output. When this parameter is used, <code>DescribeImages</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. You can see the remaining results of the initial request by sending another <code>DescribeImages</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter isn't used, then <code>DescribeImages</code> returns up to 100 results and a <code>nextToken</code> value, if applicable. If you specify images with <code>imageIds</code>, you can't use this option.</p>

        Raises:
            capo_ecr_public.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested doesn't exist in the specified repository. Check the image tag or digest. To list the images in a repository, use <code>DescribeImages</code> or <code>DescribeImageTags</code>, or for a premium repository that you're entitled to, <code>DescribeEntitledImages</code> or <code>DescribeEntitledImageTags</code>.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.describe_images_request.DescribeImagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.describe_images_response.DescribeImagesResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.describe_images

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.describe_images.async_describe_images(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImages")
        )
        input_: capo_ecr_public.types.describe_images_request.DescribeImagesRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_type is not None:
            input_["repository_type"] = repository_type
        if image_ids is not None:
            input_["image_ids"] = image_ids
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

    async def iter_describe_images(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
        image_ids: Optional[
            "capo_ecr_public.types.image_identifier_list.ImageIdentifierList"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr_public.types.image_detail.ImageDetail]":
        _token = next_token
        while True:
            _response = await self.describe_images(
                config_overrides=config_overrides,
                registry_id=registry_id,
                repository_name=repository_name,
                repository_type=repository_type,
                image_ids=image_ids,
                next_token=_token,
                max_results=max_results,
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
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        image_id: "capo_ecr_public.types.image_identifier.ImageIdentifier",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_ecr_public.types.hundred_max_results.HundredMaxResults"
        ] = None,
    ) -> "capo_ecr_public.types.describe_image_scan_findings_response.DescribeImageScanFindingsResponse":
        """<p>Returns the scan status and vulnerability findings for an image in a premium repository. Images in premium repositories are scanned automatically when they're pushed, and are rescanned as new vulnerabilities are published. Image scanning isn't currently supported for free repositories.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repository where the image is. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The repository that contains the image to describe scan findings for.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. Currently, image scanning is supported only for premium repositories, so you must specify <code>PREMIUM</code>. If you don't specify a type, Amazon ECR uses <code>FREE</code>, and the request fails with <code>ValidationException</code>.</p>
            image_id (capo_ecr_public.types.image_identifier.ImageIdentifier): <p>The image ID of the image to describe scan findings for.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeImageScanFindings</code> request where you used <code>maxResults</code> and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of results that <code>DescribeImageScanFindings</code> returns in paginated output. When you use this parameter, <code>DescribeImageScanFindings</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>DescribeImageScanFindings</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 100. If you don't use this parameter, <code>DescribeImageScanFindings</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>

        Raises:
            capo_ecr_public.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested doesn't exist in the specified repository. Check the image tag or digest. To list the images in a repository, use <code>DescribeImages</code> or <code>DescribeImageTags</code>, or for a premium repository that you're entitled to, <code>DescribeEntitledImages</code> or <code>DescribeEntitledImageTags</code>.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.scan_not_found_exception.ScanNotFoundException: <p>The specified image scan can't be found. Make sure that the image has been scanned.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.validation_exception.ValidationException: <p>There was an error validating the request. Check the request parameters and try again.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To describe the scan findings for an image in a premium repository
            This example describes the vulnerability scan findings for an image in the premium repository my-premium-repository.

            >>> await client.describe_image_scan_findings(repository_name='my-premium-repository', repository_type='PREMIUM', image_id={'imageDigest': 'sha256:f5c12bd3e4b8b1a2a3a5d5d0e6c4b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.describe_image_scan_findings_request.DescribeImageScanFindingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.describe_image_scan_findings_response.DescribeImageScanFindingsResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.describe_image_scan_findings

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.describe_image_scan_findings.async_describe_image_scan_findings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImageScanFindings")
        )
        input_: capo_ecr_public.types.describe_image_scan_findings_request.DescribeImageScanFindingsRequest = {
            "repository_name": repository_name,
            "image_id": image_id,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_type is not None:
            input_["repository_type"] = repository_type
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
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        image_id: "capo_ecr_public.types.image_identifier.ImageIdentifier",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_ecr_public.types.hundred_max_results.HundredMaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_ecr_public.types.image_scan_finding.ImageScanFinding]":
        _token = next_token
        while True:
            _response = await self.describe_image_scan_findings(
                config_overrides=config_overrides,
                registry_id=registry_id,
                repository_name=repository_name,
                repository_type=repository_type,
                image_id=image_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("image_scan_findings", "findings"))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def wait_until_image_scan_complete(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        image_id: "capo_ecr_public.types.image_identifier.ImageIdentifier",
        max_wait_time: float,
        min_delay: float = 10,
        max_delay: float = 120,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional[
            "capo_ecr_public.types.hundred_max_results.HundredMaxResults"
        ] = None,
    ) -> "capo_ecr_public.types.describe_image_scan_findings_response.DescribeImageScanFindingsResponse":
        """Wait until an image scan is complete and findings can be accessed

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repository where the image is. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The repository that contains the image to describe scan findings for.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. Currently, image scanning is supported only for premium repositories, so you must specify <code>PREMIUM</code>. If you don't specify a type, Amazon ECR uses <code>FREE</code>, and the request fails with <code>ValidationException</code>.</p>
            image_id (capo_ecr_public.types.image_identifier.ImageIdentifier): <p>The image ID of the image to describe scan findings for.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeImageScanFindings</code> request where you used <code>maxResults</code> and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of results that <code>DescribeImageScanFindings</code> returns in paginated output. When you use this parameter, <code>DescribeImageScanFindings</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>DescribeImageScanFindings</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 100. If you don't use this parameter, <code>DescribeImageScanFindings</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_ecr_public.types.describe_image_scan_findings_response.DescribeImageScanFindingsResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_image_scan_findings(  # noqa: F841
                    config_overrides=config_overrides,
                    registry_id=registry_id,
                    repository_name=repository_name,
                    repository_type=repository_type,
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
                "ACTIVE",
            ):
                return op_output
            elif op_error is not None and op_error.code == "ScanNotFoundException":
                pass
            elif op_output is not None and path_matches(
                jmespath.search("image_scan_status.status", op_output),
                "stringEquals",
                "FAILED",
            ):
                raise WaiterFailedError(
                    "image_scan_complete",
                    "output imageScanStatus.status stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("image_scan_status.status", op_output),
                "stringEquals",
                "UNSUPPORTED_IMAGE",
            ):
                raise WaiterFailedError(
                    "image_scan_complete",
                    "output imageScanStatus.status stringEquals UNSUPPORTED_IMAGE (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("image_scan_status.status", op_output),
                "stringEquals",
                "SCAN_ELIGIBILITY_EXPIRED",
            ):
                raise WaiterFailedError(
                    "image_scan_complete",
                    "output imageScanStatus.status stringEquals SCAN_ELIGIBILITY_EXPIRED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("image_scan_status.status", op_output),
                "stringEquals",
                "FINDINGS_UNAVAILABLE",
            ):
                raise WaiterFailedError(
                    "image_scan_complete",
                    "output imageScanStatus.status stringEquals FINDINGS_UNAVAILABLE (state=failure)",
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

    async def describe_image_tags(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr_public.types.describe_image_tags_response.DescribeImageTagsResponse":
        """<p>Returns the image tag details for a repository in a public registry.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repository where images are described. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository that contains the image tag details to describe.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeImageTags</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>. If you specify images with <code>imageIds</code>, you can't use this option.</p>
            max_results (int, optional): <p>The maximum number of repository results that's returned by <code>DescribeImageTags</code> in paginated output. When this parameter is used, <code>DescribeImageTags</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. You can see the remaining results of the initial request by sending another <code>DescribeImageTags</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter isn't used, then <code>DescribeImageTags</code> returns up to 100 results and a <code>nextToken</code> value, if applicable. If you specify images with <code>imageIds</code>, you can't use this option.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.describe_image_tags_request.DescribeImageTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.describe_image_tags_response.DescribeImageTagsResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.describe_image_tags

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.describe_image_tags.async_describe_image_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImageTags")
        )
        input_: capo_ecr_public.types.describe_image_tags_request.DescribeImageTagsRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_type is not None:
            input_["repository_type"] = repository_type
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

    async def iter_describe_image_tags(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr_public.types.image_tag_detail.ImageTagDetail]":
        _token = next_token
        while True:
            _response = await self.describe_image_tags(
                config_overrides=config_overrides,
                registry_id=registry_id,
                repository_name=repository_name,
                repository_type=repository_type,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("image_tag_details",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_premium_repositories(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_names: Optional[
            "capo_ecr_public.types.repository_name_list.RepositoryNameList"
        ] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
    ) -> "capo_ecr_public.types.describe_premium_repositories_response.DescribePremiumRepositoriesResponse":
        """<p>Describes the premium repositories in a public registry, including their Amazon Web Services Marketplace products, associated repositories, and state. Repositories in the <code>DRAFT</code>, <code>AVAILABLE</code>, and <code>HIDDEN</code> states are returned.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repositories to describe. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_names (list[str], optional): <p>The names of the premium repositories to describe. If this parameter isn't specified, all premium repositories in the registry are described. If you specify repository names, you can't use <code>maxResults</code> or <code>nextToken</code>.</p>
            max_results (int, optional): <p>The maximum number of results that <code>DescribePremiumRepositories</code> returns in paginated output. When you use this parameter, <code>DescribePremiumRepositories</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>DescribePremiumRepositories</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 1000. If you don't use this parameter, <code>DescribePremiumRepositories</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribePremiumRepositories</code> request where you used <code>maxResults</code> and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To describe the premium repositories in a registry
            This example describes all of the premium repositories in your default registry.

            >>> await client.describe_premium_repositories()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.describe_premium_repositories_request.DescribePremiumRepositoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.describe_premium_repositories_response.DescribePremiumRepositoriesResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.describe_premium_repositories

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.describe_premium_repositories.async_describe_premium_repositories(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribePremiumRepositories")
        )
        input_: capo_ecr_public.types.describe_premium_repositories_request.DescribePremiumRepositoriesRequest = {}
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_names is not None:
            input_["repository_names"] = repository_names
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

    async def iter_describe_premium_repositories(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_names: Optional[
            "capo_ecr_public.types.repository_name_list.RepositoryNameList"
        ] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_ecr_public.types.premium_repository.PremiumRepository]":
        _token = next_token
        while True:
            _response = await self.describe_premium_repositories(
                config_overrides=config_overrides,
                registry_id=registry_id,
                repository_names=repository_names,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("repositories",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_registries(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> (
        "capo_ecr_public.types.describe_registries_response.DescribeRegistriesResponse"
    ):
        """<p>Returns details for a public registry.</p>

        Args:
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeRegistries</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of repository results that's returned by <code>DescribeRegistries</code> in paginated output. When this parameter is used, <code>DescribeRegistries</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>DescribeRegistries</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter isn't used, then <code>DescribeRegistries</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.describe_registries_request.DescribeRegistriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.describe_registries_response.DescribeRegistriesResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.describe_registries

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.describe_registries.async_describe_registries(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeRegistries")
        )
        input_: capo_ecr_public.types.describe_registries_request.DescribeRegistriesRequest = {}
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

    async def iter_describe_registries(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr_public.types.registry.Registry]":
        _token = next_token
        while True:
            _response = await self.describe_registries(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("registries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_repositories(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_names: Optional[
            "capo_ecr_public.types.repository_name_list.RepositoryNameList"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "capo_ecr_public.types.describe_repositories_response.DescribeRepositoriesResponse":
        """<p>Describes repositories that are in a public registry.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the registry that contains the repositories to be described. If you do not specify a registry, the default public registry is assumed.</p>
            repository_names (list[str], optional): <p>A list of repositories to describe. If this parameter is omitted, then all repositories in a registry are described.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeRepositories</code> request where <code>maxResults</code> was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>. If you specify repositories with <code>repositoryNames</code>, you can't use this option.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>
            max_results (int, optional): <p>The maximum number of repository results that's returned by <code>DescribeRepositories</code> in paginated output. When this parameter is used, <code>DescribeRepositories</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. You can see the remaining results of the initial request by sending another <code>DescribeRepositories</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 1000. If this parameter isn't used, then <code>DescribeRepositories</code> returns up to 100 results and a <code>nextToken</code> value, if applicable. If you specify repositories with <code>repositoryNames</code>, you can't use this option.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.describe_repositories_request.DescribeRepositoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.describe_repositories_response.DescribeRepositoriesResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.describe_repositories

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.describe_repositories.async_describe_repositories(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeRepositories")
        )
        input_: capo_ecr_public.types.describe_repositories_request.DescribeRepositoriesRequest = {}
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
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        repository_names: Optional[
            "capo_ecr_public.types.repository_name_list.RepositoryNameList"
        ] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_ecr_public.types.repository.Repository]":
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

    async def disassociate_repositories(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        repository_type: "capo_ecr_public.types.repository_type.RepositoryType",
        associated_repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        associated_repository_type: "capo_ecr_public.types.repository_type.RepositoryType",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.disassociate_repositories_response.DisassociateRepositoriesResponse":
        """<p>Removes the association between two repositories in a public registry. One repository must be <code>FREE</code> and the other must be <code>PREMIUM</code>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repositories to disassociate. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the source repository.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType): <p>The type of the source repository. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>
            associated_repository_name (str): <p>The name of the repository to disassociate from the source repository.</p>
            associated_repository_type (capo_ecr_public.types.repository_type.RepositoryType): <p>The type of the repository to disassociate from the source repository. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>

        Raises:
            capo_ecr_public.errors.association_not_found_exception.AssociationNotFoundException: <p>The specified repositories aren't associated. Check the repository names and types, and use <code>DescribePremiumRepositories</code> or <code>DescribeRepositories</code> to check the current association.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To disassociate a free repository from a premium repository
            This example removes the association between the premium repository my-premium-repository and the free repository my-free-repository.

            >>> await client.disassociate_repositories(repository_name='my-premium-repository', repository_type='PREMIUM', associated_repository_name='my-free-repository', associated_repository_type='FREE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.disassociate_repositories_request.DisassociateRepositoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.disassociate_repositories_response.DisassociateRepositoriesResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.disassociate_repositories

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.disassociate_repositories.async_disassociate_repositories(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateRepositories")
        )
        input_: capo_ecr_public.types.disassociate_repositories_request.DisassociateRepositoriesRequest = {
            "repository_name": repository_name,
            "repository_type": repository_type,
            "associated_repository_name": associated_repository_name,
            "associated_repository_type": associated_repository_type,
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

    async def get_authorization_token(
        self, *, config_overrides: Optional[AsyncECRPUBLICClientConfig] = None
    ) -> "capo_ecr_public.types.get_authorization_token_response.GetAuthorizationTokenResponse":
        """<p>Retrieves an authorization token. An authorization token represents your IAM authentication credentials. You can use it to access any Amazon ECR registry that your IAM principal has access to. The authorization token is valid for 12 hours. This API requires the <code>ecr-public:GetAuthorizationToken</code> and <code>sts:GetServiceBearerToken</code> permissions.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.get_authorization_token_request.GetAuthorizationTokenRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.get_authorization_token_response.GetAuthorizationTokenResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.get_authorization_token

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.get_authorization_token.async_get_authorization_token(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAuthorizationToken")
        )
        input_: capo_ecr_public.types.get_authorization_token_request.GetAuthorizationTokenRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_download_url_for_publisher_report(
        self,
        *,
        report_id: "capo_ecr_public.types.publisher_report_id.PublisherReportId",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
    ) -> "capo_ecr_public.types.get_download_url_for_publisher_report_response.GetDownloadUrlForPublisherReportResponse":
        """<p>Returns a URL that you can use to download a publisher report as a compressed CSV file. You can download only reports for your own account. Use <code>ListPublisherReports</code> to get the report IDs.</p>

        Args:
            report_id (str): <p>The ID of the publisher report to download.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.publisher_report_not_found_exception.PublisherReportNotFoundException: <p>The specified publisher report can't be found. Check the report ID, and use <code>ListPublisherReports</code> to list the available reports.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get a download URL for a publisher report
            This example returns a URL that you can use to download a publisher report.

            >>> await client.get_download_url_for_publisher_report(report_id='k3x9q0m2v7b1n8z4c6w5ta')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.get_download_url_for_publisher_report_request.GetDownloadUrlForPublisherReportRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.get_download_url_for_publisher_report_response.GetDownloadUrlForPublisherReportResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.get_download_url_for_publisher_report

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.get_download_url_for_publisher_report.async_get_download_url_for_publisher_report(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDownloadUrlForPublisherReport")
        )
        input_: capo_ecr_public.types.get_download_url_for_publisher_report_request.GetDownloadUrlForPublisherReportRequest = {
            "report_id": report_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_premium_repository_catalog_data(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.get_premium_repository_catalog_data_response.GetPremiumRepositoryCatalogDataResponse":
        """<p>Retrieves the catalog data that's associated with a premium repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the premium repository to retrieve the catalog data for.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_catalog_data_not_found_exception.RepositoryCatalogDataNotFoundException: <p>The repository catalog data doesn't exist. Use <code>PutRepositoryCatalogData</code> or <code>PutPremiumRepositoryCatalogData</code> to set the catalog data for the repository.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the catalog data for a premium repository
            This example gets the catalog data for the premium repository my-premium-repository.

            >>> await client.get_premium_repository_catalog_data(repository_name='my-premium-repository')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.get_premium_repository_catalog_data_request.GetPremiumRepositoryCatalogDataRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.get_premium_repository_catalog_data_response.GetPremiumRepositoryCatalogDataResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.get_premium_repository_catalog_data

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.get_premium_repository_catalog_data.async_get_premium_repository_catalog_data(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPremiumRepositoryCatalogData")
        )
        input_: capo_ecr_public.types.get_premium_repository_catalog_data_request.GetPremiumRepositoryCatalogDataRequest = {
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

    async def get_premium_repository_policy(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.get_premium_repository_policy_response.GetPremiumRepositoryPolicyResponse":
        """<p>Retrieves the repository policy for the specified premium repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the premium repository with the policy to retrieve.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.repository_policy_not_found_exception.RepositoryPolicyNotFoundException: <p>The specified repository and registry combination doesn't have an associated repository policy. Use <code>SetRepositoryPolicy</code> or <code>SetPremiumRepositoryPolicy</code> to set a policy on the repository.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the policy of a premium repository
            This example gets the repository policy of the premium repository my-premium-repository.

            >>> await client.get_premium_repository_policy(repository_name='my-premium-repository')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.get_premium_repository_policy_request.GetPremiumRepositoryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.get_premium_repository_policy_response.GetPremiumRepositoryPolicyResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.get_premium_repository_policy

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.get_premium_repository_policy.async_get_premium_repository_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPremiumRepositoryPolicy")
        )
        input_: capo_ecr_public.types.get_premium_repository_policy_request.GetPremiumRepositoryPolicyRequest = {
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

    async def get_registry_catalog_data(
        self, *, config_overrides: Optional[AsyncECRPUBLICClientConfig] = None
    ) -> "capo_ecr_public.types.get_registry_catalog_data_response.GetRegistryCatalogDataResponse":
        """<p>Retrieves catalog metadata for a public registry.</p>

        Raises:
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.get_registry_catalog_data_request.GetRegistryCatalogDataRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.get_registry_catalog_data_response.GetRegistryCatalogDataResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.get_registry_catalog_data

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.get_registry_catalog_data.async_get_registry_catalog_data(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRegistryCatalogData")
        )
        input_: capo_ecr_public.types.get_registry_catalog_data_request.GetRegistryCatalogDataRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_repository_catalog_data(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.get_repository_catalog_data_response.GetRepositoryCatalogDataResponse":
        """<p>Retrieve catalog metadata for a repository in a public registry. This metadata is displayed publicly in the Amazon ECR Public Gallery.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the registry that contains the repositories to be described. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository to retrieve the catalog metadata for.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_catalog_data_not_found_exception.RepositoryCatalogDataNotFoundException: <p>The repository catalog data doesn't exist. Use <code>PutRepositoryCatalogData</code> or <code>PutPremiumRepositoryCatalogData</code> to set the catalog data for the repository.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.get_repository_catalog_data_request.GetRepositoryCatalogDataRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.get_repository_catalog_data_response.GetRepositoryCatalogDataResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.get_repository_catalog_data

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.get_repository_catalog_data.async_get_repository_catalog_data(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRepositoryCatalogData")
        )
        input_: capo_ecr_public.types.get_repository_catalog_data_request.GetRepositoryCatalogDataRequest = {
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

    async def get_repository_policy(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.get_repository_policy_response.GetRepositoryPolicyResponse":
        """<p>Retrieves the repository policy for the specified repository.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repository. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository with the policy to retrieve.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.repository_policy_not_found_exception.RepositoryPolicyNotFoundException: <p>The specified repository and registry combination doesn't have an associated repository policy. Use <code>SetRepositoryPolicy</code> or <code>SetPremiumRepositoryPolicy</code> to set a policy on the repository.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.get_repository_policy_request.GetRepositoryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.get_repository_policy_response.GetRepositoryPolicyResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.get_repository_policy

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.get_repository_policy.async_get_repository_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRepositoryPolicy")
        )
        input_: capo_ecr_public.types.get_repository_policy_request.GetRepositoryPolicyRequest = {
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

    async def initiate_layer_upload(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional[
            "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
        ] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
    ) -> "capo_ecr_public.types.initiate_layer_upload_response.InitiateLayerUploadResponse":
        """<p>Notifies Amazon ECR that you intend to upload an image layer.</p> <p>When an image is pushed, the InitiateLayerUpload API is called once for each image layer that hasn't already been uploaded. Whether an image layer uploads is determined by the BatchCheckLayerAvailability API action.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID, or registry alias, that's associated with the registry to which you intend to upload layers. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository that you want to upload layers to.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.registry_not_found_exception.RegistryNotFoundException: <p>The registry doesn't exist.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.initiate_layer_upload_request.InitiateLayerUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.initiate_layer_upload_response.InitiateLayerUploadResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.initiate_layer_upload

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.initiate_layer_upload.async_initiate_layer_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("InitiateLayerUpload")
        )
        input_: capo_ecr_public.types.initiate_layer_upload_request.InitiateLayerUploadRequest = {
            "repository_name": repository_name
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_type is not None:
            input_["repository_type"] = repository_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_publisher_reports(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        report_type: Optional[
            "capo_ecr_public.types.publisher_report_type.PublisherReportType"
        ] = None,
        granularity: Optional[
            "capo_ecr_public.types.publisher_report_granularity.PublisherReportGranularity"
        ] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
    ) -> "capo_ecr_public.types.list_publisher_reports_response.ListPublisherReportsResponse":
        """<p>Lists the publisher reports for your public registry that were created in the last 365 days. Each report is a compressed CSV file. Reports include images in your premium repositories and in free repositories that are associated with a premium repository.</p>

        Args:
            report_type (capo_ecr_public.types.publisher_report_type.PublisherReportType, optional): <p>The type of report to list. If you don't specify a type, reports of all types are listed. Valid values:</p> <ul> <li> <p> <code>SUMMARY</code>: The number of pulls and version checks for each image.</p> </li> <li> <p> <code>TRENDS</code>: The same counts for each image, broken down by the country, cloud provider, client, domain and company of the puller.</p> </li> </ul>
            granularity (capo_ecr_public.types.publisher_report_granularity.PublisherReportGranularity, optional): <p>The time period that each report covers. If you don't specify a granularity, reports of all granularities are listed. Valid values:</p> <ul> <li> <p> <code>WEEKLY</code>: Each report covers one week, from Monday to Sunday.</p> </li> <li> <p> <code>MONTHLY</code>: Each report covers one calendar month.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of results that <code>ListPublisherReports</code> returns in paginated output. When you use this parameter, <code>ListPublisherReports</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>ListPublisherReports</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 1000. If you don't use this parameter, <code>ListPublisherReports</code> returns up to 100 results and a <code>nextToken</code> value, if applicable. A page can contain fewer than <code>maxResults</code> reports, so use <code>nextToken</code> to check for more.</p>
            next_token (str, optional): <p>The <code>nextToken</code> value that's returned from a previous paginated <code>ListPublisherReports</code> request. Pagination continues from the end of the previous results. You must specify the same <code>reportType</code> and <code>granularity</code> values as the request that returned the token; otherwise, the request fails with <code>InvalidParameterException</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the monthly summary reports for a registry
            This example lists the monthly summary publisher reports that are available for your public registry.

            >>> await client.list_publisher_reports(report_type='SUMMARY', granularity='MONTHLY')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.list_publisher_reports_request.ListPublisherReportsRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.list_publisher_reports_response.ListPublisherReportsResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.list_publisher_reports

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.list_publisher_reports.async_list_publisher_reports(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPublisherReports")
        )
        input_: capo_ecr_public.types.list_publisher_reports_request.ListPublisherReportsRequest = {}
        if report_type is not None:
            input_["report_type"] = report_type
        if granularity is not None:
            input_["granularity"] = granularity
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

    async def iter_list_publisher_reports(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        report_type: Optional[
            "capo_ecr_public.types.publisher_report_type.PublisherReportType"
        ] = None,
        granularity: Optional[
            "capo_ecr_public.types.publisher_report_granularity.PublisherReportGranularity"
        ] = None,
        max_results: Optional["capo_ecr_public.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_ecr_public.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_ecr_public.types.publisher_report.PublisherReport]":
        _token = next_token
        while True:
            _response = await self.list_publisher_reports(
                config_overrides=config_overrides,
                report_type=report_type,
                granularity=granularity,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("reports",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_ecr_public.types.arn.Arn",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
    ) -> "capo_ecr_public.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>List the tags for an Amazon ECR Public resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported resource is an Amazon ECR Public repository.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_ecr_public.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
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
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        image_manifest: "capo_ecr_public.types.image_manifest.ImageManifest",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional[
            "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
        ] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
        image_manifest_media_type: Optional[
            "capo_ecr_public.types.media_type.MediaType"
        ] = None,
        image_tag: Optional["capo_ecr_public.types.image_tag.ImageTag"] = None,
        image_digest: Optional["capo_ecr_public.types.image_digest.ImageDigest"] = None,
    ) -> "capo_ecr_public.types.put_image_response.PutImageResponse":
        """<p>Creates or updates the image manifest and tags that are associated with an image.</p> <p>When an image is pushed and all new image layers have been uploaded, the PutImage API is called once to create or update the image manifest and the tags that are associated with the image.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID, or registry alias, that's associated with the public registry that contains the repository where the image is put. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository where the image is put.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>
            image_manifest (str): <p>The image manifest that corresponds to the image to be uploaded.</p>
            image_manifest_media_type (str, optional): <p>The media type of the image manifest. If you push an image manifest that doesn't contain the <code>mediaType</code> field, you must specify the <code>imageManifestMediaType</code> in the request.</p>
            image_tag (str, optional): <p>The tag to associate with the image. This parameter is optional.</p>
            image_digest (str, optional): <p>The image digest of the image manifest that corresponds to the image.</p>

        Raises:
            capo_ecr_public.errors.conflict_exception.ConflictException: <p>Another operation is in progress on the same resource. Wait and then retry the request.</p>
            capo_ecr_public.errors.image_already_exists_exception.ImageAlreadyExistsException: <p>The specified image has already been pushed, and there were no changes to the manifest or image tag after the last push.</p>
            capo_ecr_public.errors.image_digest_does_not_match_exception.ImageDigestDoesNotMatchException: <p>The specified image digest doesn't match the digest that Amazon ECR calculated for the image.</p>
            capo_ecr_public.errors.image_tag_already_exists_exception.ImageTagAlreadyExistsException: <p>The specified image is tagged with a tag that already exists. The repository is configured for tag immutability.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.layers_not_found_exception.LayersNotFoundException: <p>The specified layers can't be found, or the specified layer isn't valid for this repository.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.referenced_images_not_found_exception.ReferencedImagesNotFoundException: <p>The manifest list is referencing an image that doesn't exist.</p>
            capo_ecr_public.errors.registry_not_found_exception.RegistryNotFoundException: <p>The registry doesn't exist.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.validation_exception.ValidationException: <p>There was an error validating the request. Check the request parameters and try again.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.put_image_request.PutImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.put_image_response.PutImageResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.put_image

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.put_image.async_put_image(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutImage")
        )
        input_: capo_ecr_public.types.put_image_request.PutImageRequest = {
            "repository_name": repository_name,
            "image_manifest": image_manifest,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_type is not None:
            input_["repository_type"] = repository_type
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

    async def put_premium_repository_catalog_data(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        catalog_data: "capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.put_premium_repository_catalog_data_response.PutPremiumRepositoryCatalogDataResponse":
        """<p>Updates the catalog data for a premium repository. Fields that you include replace the stored values, and fields that you leave out aren't changed. A premium repository is listed in the Amazon ECR Public Gallery when it's <code>AVAILABLE</code> and at least one of its Amazon Web Services Marketplace products is public.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the premium repository to create or update the catalog data for.</p>
            catalog_data (capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput): <p>An object that contains the catalog data to update for the premium repository. Fields that you leave out aren't changed. To remove the logo, specify an empty <code>logoImageBlob</code>.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To set the catalog data for a premium repository
            This example sets the catalog data for the premium repository my-premium-repository. The new catalog data replaces the existing catalog data.

            >>> await client.put_premium_repository_catalog_data(repository_name='my-premium-repository', catalog_data={'description': 'Hardened base image with premium support', 'architectures': ['x86-64', 'ARM 64'], 'operatingSystems': ['Linux'], 'categories': ['BASE_IMAGES', 'SECURITY']})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.put_premium_repository_catalog_data_request.PutPremiumRepositoryCatalogDataRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.put_premium_repository_catalog_data_response.PutPremiumRepositoryCatalogDataResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.put_premium_repository_catalog_data

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.put_premium_repository_catalog_data.async_put_premium_repository_catalog_data(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutPremiumRepositoryCatalogData")
        )
        input_: capo_ecr_public.types.put_premium_repository_catalog_data_request.PutPremiumRepositoryCatalogDataRequest = {
            "repository_name": repository_name,
            "catalog_data": catalog_data,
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

    async def put_premium_repository_products(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        marketplace_products: "capo_ecr_public.types.marketplace_product_id_list.MarketplaceProductIdList",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.put_premium_repository_products_response.PutPremiumRepositoryProductsResponse":
        """<p>Replaces the list of Amazon Web Services Marketplace products for a premium repository. You must specify the full list of products, from one to five. To add a product, include it with the existing products.</p> <p>You can remove a product only while the repository is in the <code>DRAFT</code> state. After the repository leaves the <code>DRAFT</code> state, you can only add products. A request that leaves out an existing product fails with <code>InvalidParameterException</code>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the premium repository to set the products for.</p>
            marketplace_products (list[str]): <p>The full list of Amazon Web Services Marketplace product IDs for the premium repository. This list replaces the existing list. You can specify from one to five product IDs. Your account must own each product, and each product must have an Amazon ECR Public Premium delivery option. You can't specify the same product ID more than once.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To add a product to a premium repository
            This example adds the AWS Marketplace product prod-9f2EXAMPLE108 to the premium repository my-premium-repository. You must provide the full list of products, so the request also includes the existing product prod-ad8EXAMPLE651.

            >>> await client.put_premium_repository_products(repository_name='my-premium-repository', marketplace_products=['prod-ad8EXAMPLE651', 'prod-9f2EXAMPLE108'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.put_premium_repository_products_request.PutPremiumRepositoryProductsRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.put_premium_repository_products_response.PutPremiumRepositoryProductsResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.put_premium_repository_products

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.put_premium_repository_products.async_put_premium_repository_products(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutPremiumRepositoryProducts")
        )
        input_: capo_ecr_public.types.put_premium_repository_products_request.PutPremiumRepositoryProductsRequest = {
            "repository_name": repository_name,
            "marketplace_products": marketplace_products,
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

    async def put_registry_catalog_data(
        self,
        *,
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        display_name: Optional[
            "capo_ecr_public.types.registry_display_name.RegistryDisplayName"
        ] = None,
        description: Optional[
            "capo_ecr_public.types.registry_description.RegistryDescription"
        ] = None,
        logo_image_blob: Optional[
            "capo_ecr_public.types.logo_image_blob.LogoImageBlob"
        ] = None,
    ) -> "capo_ecr_public.types.put_registry_catalog_data_response.PutRegistryCatalogDataResponse":
        """<p>Create or update the catalog data for a public registry.</p>

        Args:
            display_name (str, optional): <p>The display name for a public registry. The display name is shown as the repository author in the Amazon ECR Public Gallery.</p> <note> <p>The registry display name is only publicly visible in the Amazon ECR Public Gallery for verified accounts.</p> </note>
            description (str, optional): <p>A description of the public registry. This description is shown in the Amazon ECR Public Gallery.</p>
            logo_image_blob (bytes, optional): <p>The base64-encoded logo image for the public registry. This logo is shown in the Amazon ECR Public Gallery.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.put_registry_catalog_data_request.PutRegistryCatalogDataRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.put_registry_catalog_data_response.PutRegistryCatalogDataResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.put_registry_catalog_data

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.put_registry_catalog_data.async_put_registry_catalog_data(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutRegistryCatalogData")
        )
        input_: capo_ecr_public.types.put_registry_catalog_data_request.PutRegistryCatalogDataRequest = {}
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if logo_image_blob is not None:
            input_["logo_image_blob"] = logo_image_blob

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_repository_catalog_data(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        catalog_data: "capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> "capo_ecr_public.types.put_repository_catalog_data_response.PutRepositoryCatalogDataResponse":
        """<p>Creates or updates the catalog data for a repository in a public registry.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry the repository is in. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository to create or update the catalog data for.</p>
            catalog_data (capo_ecr_public.types.repository_catalog_data_input.RepositoryCatalogDataInput): <p>An object containing the catalog data for a repository. This data is publicly visible in the Amazon ECR Public Gallery.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.put_repository_catalog_data_request.PutRepositoryCatalogDataRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.put_repository_catalog_data_response.PutRepositoryCatalogDataResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.put_repository_catalog_data

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.put_repository_catalog_data.async_put_repository_catalog_data(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutRepositoryCatalogData")
        )
        input_: capo_ecr_public.types.put_repository_catalog_data_request.PutRepositoryCatalogDataRequest = {
            "repository_name": repository_name,
            "catalog_data": catalog_data,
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

    async def set_image_status(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        repository_type: "capo_ecr_public.types.repository_type.RepositoryType",
        image_id: "capo_ecr_public.types.image_identifier.ImageIdentifier",
        status: "capo_ecr_public.types.image_status.ImageStatus",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        deprecation_period_days: Optional[
            "capo_ecr_public.types.deprecation_period_days.DeprecationPeriodDays"
        ] = None,
    ) -> "capo_ecr_public.types.set_image_status_response.SetImageStatusResponse":
        """<p>Sets the status of an image in a premium repository to <code>ACTIVE</code> or <code>DEPRECATED</code>. When you deprecate an image, Amazon ECR deletes it after the deprecation period ends. You can't use this operation while the repository is in the <code>DRAFT</code> state.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the image. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the repository that contains the image.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType): <p>The type of the repository. You can set the image status only in a <code>PREMIUM</code> repository.</p>
            image_id (capo_ecr_public.types.image_identifier.ImageIdentifier): <p>The image ID of the image to set the status for. If you specify a tag, the tag is resolved to the digest of the image that it currently points to, and the status is set on that image.</p>
            status (capo_ecr_public.types.image_status.ImageStatus): <p>The status to set on the image. Valid values:</p> <ul> <li> <p> <code>ACTIVE</code>: Cancels a pending deletion. You can do this only before the scheduled deletion time.</p> </li> <li> <p> <code>DEPRECATED</code>: Schedules the image for deletion after the deprecation period.</p> </li> </ul> <p>After the scheduled deletion time, you can't change the status of the image.</p> <p>If the image is part of a manifest list, Amazon ECR requires that a manifest list is deleted before the images that it references. To deprecate an image that a manifest list references, deprecate the manifest list first, with a scheduled deletion time before the image's. You can't set a manifest list to <code>ACTIVE</code> while it references deprecated images. Requests that break these rules fail with <code>ValidationException</code>.</p>
            deprecation_period_days (int, optional): <p>The number of days that Amazon ECR waits before it deletes the deprecated image. You can specify a value between 90 and 365. This parameter is required when you set <code>status</code> to <code>DEPRECATED</code>. Don't specify it when you set <code>status</code> to <code>ACTIVE</code>.</p>

        Raises:
            capo_ecr_public.errors.conflict_exception.ConflictException: <p>Another operation is in progress on the same resource. Wait and then retry the request.</p>
            capo_ecr_public.errors.image_not_found_exception.ImageNotFoundException: <p>The image requested doesn't exist in the specified repository. Check the image tag or digest. To list the images in a repository, use <code>DescribeImages</code> or <code>DescribeImageTags</code>, or for a premium repository that you're entitled to, <code>DescribeEntitledImages</code> or <code>DescribeEntitledImageTags</code>.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.validation_exception.ValidationException: <p>There was an error validating the request. Check the request parameters and try again.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To deprecate an image in a premium repository
            This example deprecates an image in the premium repository my-premium-repository with a 90-day deprecation period. Amazon ECR deletes the image within 24 hours after the scheduled deletion time.

            >>> await client.set_image_status(repository_name='my-premium-repository', repository_type='PREMIUM', image_id={'imageDigest': 'sha256:f5c12bd3e4b8b1a2a3a5d5d0e6c4b3a2f1e0d9c8b7a6f5e4d3c2b1a0f9e8d7c6'}, status='DEPRECATED', deprecation_period_days=90)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.set_image_status_request.SetImageStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.set_image_status_response.SetImageStatusResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.set_image_status

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.set_image_status.async_set_image_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SetImageStatus")
        )
        input_: capo_ecr_public.types.set_image_status_request.SetImageStatusRequest = {
            "repository_name": repository_name,
            "repository_type": repository_type,
            "image_id": image_id,
            "status": status,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if deprecation_period_days is not None:
            input_["deprecation_period_days"] = deprecation_period_days

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def set_premium_repository_policy(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        policy_text: "capo_ecr_public.types.repository_policy_text.RepositoryPolicyText",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        force: Optional["capo_ecr_public.types.force_flag.ForceFlag"] = None,
    ) -> "capo_ecr_public.types.set_premium_repository_policy_response.SetPremiumRepositoryPolicyResponse":
        """<p>Applies a repository policy to the specified premium repository to control access permissions. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policies.html">Amazon ECR repository policies</a> in the <i>Amazon Elastic Container Registry Public User Guide</i>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the premium repository to receive the policy.</p>
            policy_text (str): <p>The JSON repository policy text to apply to the premium repository. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policies.html">Amazon ECR repository policies</a> in the <i>Amazon Elastic Container Registry Public User Guide</i>.</p>
            force (bool, optional): <p>If the policy that you want to set on a premium repository policy would prevent you from setting another policy in the future, you must force the <code>SetPremiumRepositoryPolicy</code> operation. This prevents accidental premium repository lockouts.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To set the policy of a premium repository
            This example sets a repository policy on the premium repository my-premium-repository.

            >>> await client.set_premium_repository_policy(repository_name='my-premium-repository', policy_text='{"Version":"2012-10-17","Statement":[{"Sid":"AllowDescribe","Effect":"Allow","Principal":{"AWS":"arn:aws:iam::123456789012:role/ExampleRole"},"Action":["ecr-public:DescribePremiumRepositories"]}]}')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.set_premium_repository_policy_request.SetPremiumRepositoryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.set_premium_repository_policy_response.SetPremiumRepositoryPolicyResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.set_premium_repository_policy

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.set_premium_repository_policy.async_set_premium_repository_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SetPremiumRepositoryPolicy")
        )
        input_: capo_ecr_public.types.set_premium_repository_policy_request.SetPremiumRepositoryPolicyRequest = {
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

    async def set_repository_policy(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        policy_text: "capo_ecr_public.types.repository_policy_text.RepositoryPolicyText",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
        force: Optional["capo_ecr_public.types.force_flag.ForceFlag"] = None,
    ) -> "capo_ecr_public.types.set_repository_policy_response.SetRepositoryPolicyResponse":
        """<p>Applies a repository policy to the specified public repository to control access permissions. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policies.html">Amazon ECR repository policies</a> in the <i>Amazon Elastic Container Registry Public User Guide</i>.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the registry that contains the repository. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository to receive the policy.</p>
            policy_text (str): <p>The JSON repository policy text to apply to the repository. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policies.html">Amazon ECR repository policies</a> in the <i>Amazon Elastic Container Registry Public User Guide</i>.</p>
            force (bool, optional): <p>If the policy that you want to set on a repository policy would prevent you from setting another policy in the future, you must force the <code>SetRepositoryPolicy</code> operation. This prevents accidental repository lockouts.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.set_repository_policy_request.SetRepositoryPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.set_repository_policy_response.SetRepositoryPolicyResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.set_repository_policy

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.set_repository_policy.async_set_repository_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SetRepositoryPolicy")
        )
        input_: capo_ecr_public.types.set_repository_policy_request.SetRepositoryPolicyRequest = {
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

    async def set_repository_state(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        repository_type: "capo_ecr_public.types.repository_type.RepositoryType",
        state: "capo_ecr_public.types.repository_state.RepositoryState",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional["capo_ecr_public.types.registry_id.RegistryId"] = None,
    ) -> (
        "capo_ecr_public.types.set_repository_state_response.SetRepositoryStateResponse"
    ):
        """<p>Sets the state of a premium repository. Use the state to control whether the repository is shown in the Amazon ECR Public Gallery. A premium repository is listed in the Amazon ECR Public Gallery when it's <code>AVAILABLE</code> and at least one of its Amazon Web Services Marketplace products is public.</p>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID that's associated with the public registry that contains the repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>
            repository_name (str): <p>The name of the repository to set the state for.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType): <p>The type of the repository. Currently, you can set the state only for a <code>PREMIUM</code> repository. <code>FREE</code> isn't supported, and the request fails with <code>InvalidParameterException</code>.</p>
            state (capo_ecr_public.types.repository_state.RepositoryState): <p>The state to set on the repository. Valid values:</p> <ul> <li> <p> <code>AVAILABLE</code>: Entitled buyers can pull from the repository, and it's listed in the Amazon ECR Public Gallery when at least one of its Amazon Web Services Marketplace products is public.</p> </li> <li> <p> <code>HIDDEN</code>: The repository isn't listed in the Amazon ECR Public Gallery. Buyers with an active entitlement can still pull from it.</p> </li> </ul> <p>A repository can move from <code>DRAFT</code> to <code>AVAILABLE</code>, and between <code>AVAILABLE</code> and <code>HIDDEN</code>. It can't return to <code>DRAFT</code>. Other changes fail with <code>InvalidParameterException</code>. If you specify the current state, the request succeeds and nothing changes.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To make a premium repository available
            This example moves the premium repository my-premium-repository from the DRAFT state to the AVAILABLE state.

            >>> await client.set_repository_state(repository_name='my-premium-repository', repository_type='PREMIUM', state='AVAILABLE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.set_repository_state_request.SetRepositoryStateRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.set_repository_state_response.SetRepositoryStateResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.set_repository_state

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.set_repository_state.async_set_repository_state(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SetRepositoryState")
        )
        input_: capo_ecr_public.types.set_repository_state_request.SetRepositoryStateRequest = {
            "repository_name": repository_name,
            "repository_type": repository_type,
            "state": state,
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
        *,
        resource_arn: "capo_ecr_public.types.arn.Arn",
        tags: "capo_ecr_public.types.tag_list.TagList",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
    ) -> "capo_ecr_public.types.tag_resource_response.TagResourceResponse":
        """<p>Associates the specified tags to a resource with the specified <code>resourceArn</code>. If existing tags on a resource aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags associated with that resource are also deleted.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to add tags to. Currently, the supported resource is an Amazon ECR Public repository.</p>
            tags (list[capo_ecr_public.types.tag.Tag]): <p>The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.invalid_tag_parameter_exception.InvalidTagParameterException: <p>An invalid parameter has been specified. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.too_many_tags_exception.TooManyTagsException: <p>The list of tags on the repository is over the limit. A repository can have up to 50 tags. Remove tags with <code>UntagResource</code>, or specify fewer tags, then try again.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.tag_resource

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_ecr_public.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_ecr_public.types.arn.Arn",
        tag_keys: "capo_ecr_public.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
    ) -> "capo_ecr_public.types.untag_resource_response.UntagResourceResponse":
        """<p>Deletes specified tags from a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to delete tags from. Currently, the supported resource is an Amazon ECR Public repository.</p>
            tag_keys (list[str]): <p>The keys of the tags to be removed.</p>

        Raises:
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.invalid_tag_parameter_exception.InvalidTagParameterException: <p>An invalid parameter has been specified. Tag keys can have a maximum character length of 128 characters, and tag values can have a maximum length of 256 characters.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.too_many_tags_exception.TooManyTagsException: <p>The list of tags on the repository is over the limit. A repository can have up to 50 tags. Remove tags with <code>UntagResource</code>, or specify fewer tags, then try again.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.untag_resource

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_ecr_public.types.untag_resource_request.UntagResourceRequest = {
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

    async def upload_layer_part(
        self,
        *,
        repository_name: "capo_ecr_public.types.repository_name.RepositoryName",
        upload_id: "capo_ecr_public.types.upload_id.UploadId",
        part_first_byte: "capo_ecr_public.types.part_size.PartSize",
        part_last_byte: "capo_ecr_public.types.part_size.PartSize",
        layer_part_blob: "capo_ecr_public.types.layer_part_blob.LayerPartBlob",
        config_overrides: Optional[AsyncECRPUBLICClientConfig] = None,
        registry_id: Optional[
            "capo_ecr_public.types.registry_id_or_alias.RegistryIdOrAlias"
        ] = None,
        repository_type: Optional[
            "capo_ecr_public.types.repository_type.RepositoryType"
        ] = None,
    ) -> "capo_ecr_public.types.upload_layer_part_response.UploadLayerPartResponse":
        """<p>Uploads an image layer part to Amazon ECR.</p> <p>When an image is pushed, each new image layer is uploaded in parts. The maximum size of each image layer part can be 20971520 bytes (about 20MB). The UploadLayerPart API is called once for each new image layer part.</p> <note> <p>This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the <code>docker</code> CLI to pull, tag, and push images.</p> </note>

        Args:
            registry_id (str, optional): <p>The Amazon Web Services account ID, or registry alias, that's associated with the registry that you're uploading layer parts to. If you do not specify a registry, the default public registry is assumed.</p>
            repository_name (str): <p>The name of the repository that you're uploading layer parts to.</p>
            repository_type (capo_ecr_public.types.repository_type.RepositoryType, optional): <p>The type of the repository. If you don't specify a type, Amazon ECR uses <code>FREE</code>. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>
            upload_id (str): <p>The upload ID from a previous <code>InitiateLayerUpload</code> operation to associate with the layer part upload.</p>
            part_first_byte (int): <p>The position of the first byte of the layer part witin the overall image layer.</p>
            part_last_byte (int): <p>The position of the last byte of the layer part within the overall image layer.</p>
            layer_part_blob (bytes): <p>The base64-encoded layer part payload.</p>

        Raises:
            capo_ecr_public.errors.invalid_layer_part_exception.InvalidLayerPartException: <p>The layer part size isn't valid, or the first byte specified isn't consecutive to the last byte of a previous layer part upload.</p>
            capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException: <p>The specified parameter is invalid. Review the available parameters for the API request.</p>
            capo_ecr_public.errors.limit_exceeded_exception.LimitExceededException: <p>The operation didn't succeed because it would have exceeded a service limit for your account. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-service-quotas.html">Amazon ECR Public service quotas</a> in the Amazon Elastic Container Registry Public User Guide.</p>
            capo_ecr_public.errors.registry_not_found_exception.RegistryNotFoundException: <p>The registry doesn't exist.</p>
            capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException: <p>The specified repository can't be found. Check the spelling of the specified repository and ensure that you're performing operations on the correct registry.</p>
            capo_ecr_public.errors.server_exception.ServerException: <p>These errors are usually caused by a server-side issue. Retry the request. If it continues to fail, contact Amazon Web Services Support.</p>
            capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException: <p>The action isn't supported in this Region. Check that the action is available in the Amazon Web Services Region that you're using, and try again in a supported Region.</p>
            capo_ecr_public.errors.upload_not_found_exception.UploadNotFoundException: <p>The upload can't be found, or the specified upload ID isn't valid for this repository.</p>
            capo_ecr_public.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_ecr_public.types.upload_layer_part_request.UploadLayerPartRequest]",
        ) -> AsyncOperationResponse[
            "capo_ecr_public.types.upload_layer_part_response.UploadLayerPartResponse"
        ]:
            import capo_ecr_public._operations.spencer_frontend_service.upload_layer_part

            (
                output,
                http_response,
            ) = await capo_ecr_public._operations.spencer_frontend_service.upload_layer_part.async_upload_layer_part(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UploadLayerPart")
        )
        input_: capo_ecr_public.types.upload_layer_part_request.UploadLayerPartRequest = {
            "repository_name": repository_name,
            "upload_id": upload_id,
            "part_first_byte": part_first_byte,
            "part_last_byte": part_last_byte,
            "layer_part_blob": layer_part_blob,
        }
        if registry_id is not None:
            input_["registry_id"] = registry_id
        if repository_type is not None:
            input_["repository_type"] = repository_type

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
