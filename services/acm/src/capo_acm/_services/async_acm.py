"""Generated from Smithy shape ``com.amazonaws.acm#CertificateManager``."""

import random
import time
import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_acm._auth._signers
import capo_acm._auth._sigv4
from capo_acm._async import anysleep
from capo_acm._auth._identity import Credentials
from capo_acm._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_acm._auth._zapros_handler import AuthMiddleware
from capo_acm._pagination import resolve_path as _resolve_path
from capo_acm._services._aws_config import aaws_config
from capo_acm._services._pipeline import (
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
from capo_acm._waiters import path_matches
from capo_acm.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_acm.types.account_scope
    import capo_acm.types.acm_certificate_options
    import capo_acm.types.acm_revocation_reason
    import capo_acm.types.acme_account_summary
    import capo_acm.types.acme_authorization_behavior
    import capo_acm.types.acme_contact
    import capo_acm.types.acme_domain_validation_arn
    import capo_acm.types.acme_domain_validation_summary
    import capo_acm.types.acme_endpoint_arn
    import capo_acm.types.acme_endpoint_summary
    import capo_acm.types.acme_external_account_binding_arn
    import capo_acm.types.acme_external_account_binding_summary
    import capo_acm.types.add_tags_to_certificate_request
    import capo_acm.types.arn
    import capo_acm.types.certificate_arn
    import capo_acm.types.certificate_authority
    import capo_acm.types.certificate_body_blob
    import capo_acm.types.certificate_chain_blob
    import capo_acm.types.certificate_filter_statement
    import capo_acm.types.certificate_key_pair_origins
    import capo_acm.types.certificate_managed_by
    import capo_acm.types.certificate_options
    import capo_acm.types.certificate_search_result
    import capo_acm.types.certificate_serial_number
    import capo_acm.types.certificate_statuses
    import capo_acm.types.certificate_summary
    import capo_acm.types.certificate_usage
    import capo_acm.types.content_hash_identifier
    import capo_acm.types.create_acme_domain_validation_request
    import capo_acm.types.create_acme_domain_validation_response
    import capo_acm.types.create_acme_endpoint_request
    import capo_acm.types.create_acme_endpoint_response
    import capo_acm.types.create_acme_external_account_binding_request
    import capo_acm.types.create_acme_external_account_binding_response
    import capo_acm.types.delete_acme_domain_validation_request
    import capo_acm.types.delete_acme_endpoint_request
    import capo_acm.types.delete_acme_external_account_binding_request
    import capo_acm.types.delete_certificate_request
    import capo_acm.types.delete_member_certificate_authority_input
    import capo_acm.types.delete_member_certificate_authority_output
    import capo_acm.types.delete_member_certificate_input
    import capo_acm.types.delete_member_certificate_output
    import capo_acm.types.describe_acme_account_request
    import capo_acm.types.describe_acme_account_response
    import capo_acm.types.describe_acme_domain_validation_request
    import capo_acm.types.describe_acme_domain_validation_response
    import capo_acm.types.describe_acme_endpoint_request
    import capo_acm.types.describe_acme_endpoint_response
    import capo_acm.types.describe_acme_external_account_binding_request
    import capo_acm.types.describe_acme_external_account_binding_response
    import capo_acm.types.describe_certificate_request
    import capo_acm.types.describe_certificate_response
    import capo_acm.types.domain_list
    import capo_acm.types.domain_name
    import capo_acm.types.domain_name_string
    import capo_acm.types.domain_validation_option_list
    import capo_acm.types.domain_validation_summary
    import capo_acm.types.expiration
    import capo_acm.types.expiry_events_configuration
    import capo_acm.types.export_certificate_request
    import capo_acm.types.export_certificate_response
    import capo_acm.types.filters
    import capo_acm.types.finding_severity
    import capo_acm.types.get_account_configuration_response
    import capo_acm.types.get_acme_external_account_binding_credentials_request
    import capo_acm.types.get_acme_external_account_binding_credentials_response
    import capo_acm.types.get_certificate_request
    import capo_acm.types.get_certificate_response
    import capo_acm.types.get_inventory_configuration_input
    import capo_acm.types.get_inventory_configuration_output
    import capo_acm.types.get_inventory_insights_input
    import capo_acm.types.get_inventory_insights_output
    import capo_acm.types.idempotency_token
    import capo_acm.types.import_certificate_request
    import capo_acm.types.import_certificate_response
    import capo_acm.types.inventory_aggregate_request_list
    import capo_acm.types.inventory_certificate
    import capo_acm.types.inventory_expiry_notification
    import capo_acm.types.inventory_filter_statement
    import capo_acm.types.inventory_finding
    import capo_acm.types.inventory_related_resource
    import capo_acm.types.inventory_sort_order
    import capo_acm.types.inventory_status
    import capo_acm.types.inventory_tier
    import capo_acm.types.inventory_usage
    import capo_acm.types.key_algorithm
    import capo_acm.types.lifecycle_management
    import capo_acm.types.list_acme_accounts_request
    import capo_acm.types.list_acme_accounts_response
    import capo_acm.types.list_acme_domain_validations_request
    import capo_acm.types.list_acme_domain_validations_response
    import capo_acm.types.list_acme_endpoints_request
    import capo_acm.types.list_acme_endpoints_response
    import capo_acm.types.list_acme_external_account_bindings_request
    import capo_acm.types.list_acme_external_account_bindings_response
    import capo_acm.types.list_certificate_domain_validations_request
    import capo_acm.types.list_certificate_domain_validations_response
    import capo_acm.types.list_certificates_request
    import capo_acm.types.list_certificates_response
    import capo_acm.types.list_inventory_findings_input
    import capo_acm.types.list_inventory_findings_output
    import capo_acm.types.list_inventory_related_resources_input
    import capo_acm.types.list_inventory_related_resources_output
    import capo_acm.types.list_inventory_usages_input
    import capo_acm.types.list_inventory_usages_output
    import capo_acm.types.list_tags_for_certificate_request
    import capo_acm.types.list_tags_for_certificate_response
    import capo_acm.types.list_tags_for_resource_request
    import capo_acm.types.list_tags_for_resource_response
    import capo_acm.types.max_items
    import capo_acm.types.member_certificate_arn
    import capo_acm.types.member_certificate_authority_arn
    import capo_acm.types.next_token
    import capo_acm.types.passphrase_blob
    import capo_acm.types.pca_arn
    import capo_acm.types.prevalidation_options
    import capo_acm.types.private_ca_certificate_authority_status
    import capo_acm.types.private_ca_revocation_configuration
    import capo_acm.types.private_ca_revocation_reason
    import capo_acm.types.private_key_blob
    import capo_acm.types.put_account_configuration_request
    import capo_acm.types.put_inventory_configuration_input
    import capo_acm.types.put_inventory_configuration_output
    import capo_acm.types.regional_scope
    import capo_acm.types.remove_tags_from_certificate_request
    import capo_acm.types.renew_certificate_request
    import capo_acm.types.renew_member_certificate_input
    import capo_acm.types.renew_member_certificate_output
    import capo_acm.types.request_certificate_request
    import capo_acm.types.request_certificate_response
    import capo_acm.types.resend_validation_email_request
    import capo_acm.types.restore_member_certificate_authority_input
    import capo_acm.types.restore_member_certificate_authority_output
    import capo_acm.types.revocation_reason
    import capo_acm.types.revoke_acme_account_request
    import capo_acm.types.revoke_acme_external_account_binding_request
    import capo_acm.types.revoke_certificate_request
    import capo_acm.types.revoke_certificate_response
    import capo_acm.types.revoke_member_certificate_input
    import capo_acm.types.revoke_member_certificate_output
    import capo_acm.types.revoke_member_issued_certificate_input
    import capo_acm.types.revoke_member_issued_certificate_output
    import capo_acm.types.role_arn
    import capo_acm.types.root_hierarchy_type
    import capo_acm.types.root_hierarchy_types
    import capo_acm.types.search_certificates_request
    import capo_acm.types.search_certificates_response
    import capo_acm.types.search_certificates_sort_by
    import capo_acm.types.search_certificates_sort_order
    import capo_acm.types.search_inventory_input
    import capo_acm.types.search_inventory_output
    import capo_acm.types.search_max_results
    import capo_acm.types.sort_by
    import capo_acm.types.sort_field
    import capo_acm.types.sort_order
    import capo_acm.types.tag_key_list
    import capo_acm.types.tag_list
    import capo_acm.types.tag_resource_request
    import capo_acm.types.untag_resource_request
    import capo_acm.types.update_acme_domain_validation_request
    import capo_acm.types.update_acme_endpoint_request
    import capo_acm.types.update_certificate_options_request
    import capo_acm.types.update_member_certificate_authority_input
    import capo_acm.types.update_member_certificate_authority_output
    import capo_acm.types.update_member_certificate_options_input
    import capo_acm.types.update_member_certificate_options_output
    import capo_acm.types.validation_method


class AsyncACMClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    endpoint: str | None
    use_fips: bool | None
    use_dual_stack: bool | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None
    service_type: str | None


class AsyncACMClient:
    """A client for the ``ACM`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
        service_type: The service type: ACM, ACM-ACME or ACM-INVENTORY. Injected via @staticContextParams.
    """

    def __init__(
        self,
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        region: str | None = None,
        endpoint: str | None = None,
        use_fips: bool | None = None,
        use_dual_stack: bool | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
        service_type: str | None = None,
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
        self._config = AsyncACMClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "endpoint": endpoint,
                "use_fips": use_fips,
                "use_dual_stack": use_dual_stack,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
                "service_type": service_type,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncACMClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncACMClientConfig = config_overrides or {}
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
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
            service_type=overrides.get(
                "service_type", self._config.get("service_type")
            ),
        )
        return interceptors_, options_

    async def add_tags_to_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        tags: "capo_acm.types.tag_list.TagList",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Adds one or more tags to an ACM certificate. Tags are labels that you can use to identify and organize your Amazon Web Services resources. Each tag consists of a <code>key</code> and an optional <code>value</code>. You specify the certificate on input by its Amazon Resource Name (ARN). You specify the tag by using a key-value pair. </p> <note> <p>This action applies only to the <code>certificate</code> resource type. For all other ACM resource types, use <a>TagResource</a> instead.</p> </note> <p>You can apply a tag to just one certificate if you want to identify a specific characteristic of that certificate, or you can apply the same tag to multiple certificates if you want to filter for a common relationship among those certificates. Similarly, you can apply the same tag to multiple resources if you want to specify a relationship among those resources. For example, you can add the same tag to an ACM certificate and an Elastic Load Balancing load balancer to indicate that they are both used by the same website. For more information, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/tags.html">Tagging ACM certificates</a>. </p> <p>To remove one or more tags, use the <a>RemoveTagsFromCertificate</a> action. To view all of the tags that have been applied to the certificate, use the <a>ListTagsForCertificate</a> action. </p>

        Args:
            certificate_arn (str): <p>String that contains the ARN of the ACM certificate to which the tag is to be applied. This must be of the form:</p> <p> <code>arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012</code> </p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a>.</p>
            tags (list[capo_acm.types.tag.Tag]): <p>The key-value pair that defines the tag. The tag value is optional.</p>

        Raises:
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter was invalid.</p>
            capo_acm.errors.invalid_tag_exception.InvalidTagException: <p>One or both of the values that make up the key-value pair is not valid. For example, you cannot specify a tag value that begins with <code>aws:</code>.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.tag_policy_exception.TagPolicyException: <p>A specified tag did not comply with an existing tag policy and was rejected.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.too_many_tags_exception.TooManyTagsException: <p>The request contains too many tags. Try the request again with fewer tags.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.add_tags_to_certificate_request.AddTagsToCertificateRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.add_tags_to_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.add_tags_to_certificate.async_add_tags_to_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddTagsToCertificate")
        )
        input_: capo_acm.types.add_tags_to_certificate_request.AddTagsToCertificateRequest = {
            "certificate_arn": certificate_arn,
            "tags": tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_acme_domain_validation(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        domain_name: "capo_acm.types.domain_name.DomainName",
        prevalidation_options: "capo_acm.types.prevalidation_options.PrevalidationOptions",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        idempotency_token: Optional[str] = None,
        tags: Optional["capo_acm.types.tag_list.TagList"] = None,
    ) -> "capo_acm.types.create_acme_domain_validation_response.CreateAcmeDomainValidationResponse":
        """<p>Creates a domain validation for an ACME endpoint. Domain validations authorize the endpoint to issue certificates for specified domain names. You configure prevalidation to prove domain ownership.</p>

        Args:
            idempotency_token (str, optional): <p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>
            domain_name (str): <p>The domain name to validate.</p>
            prevalidation_options (capo_acm.types.prevalidation_options.PrevalidationOptions): <p>The prevalidation options for the domain.</p>
            tags (list[capo_acm.types.tag.Tag], optional): <p>One or more tags to associate with the domain validation.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service quota has been exceeded.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.create_acme_domain_validation_request.CreateAcmeDomainValidationRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.create_acme_domain_validation_response.CreateAcmeDomainValidationResponse"
        ]:
            import capo_acm._operations.certificate_manager.create_acme_domain_validation

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.create_acme_domain_validation.async_create_acme_domain_validation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAcmeDomainValidation")
        )
        input_: capo_acm.types.create_acme_domain_validation_request.CreateAcmeDomainValidationRequest = {
            "acme_endpoint_arn": acme_endpoint_arn,
            "domain_name": domain_name,
            "prevalidation_options": prevalidation_options,
        }
        if idempotency_token is None:
            idempotency_token = str(uuid.uuid4())
        input_["idempotency_token"] = idempotency_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_acme_endpoint(
        self,
        *,
        authorization_behavior: "capo_acm.types.acme_authorization_behavior.AcmeAuthorizationBehavior",
        certificate_authority: "capo_acm.types.certificate_authority.CertificateAuthority",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        idempotency_token: Optional[str] = None,
        contact: Optional["capo_acm.types.acme_contact.AcmeContact"] = None,
        tags: Optional["capo_acm.types.tag_list.TagList"] = None,
        certificate_tags: Optional["capo_acm.types.tag_list.TagList"] = None,
    ) -> "capo_acm.types.create_acme_endpoint_response.CreateAcmeEndpointResponse":
        """<p>Creates an ACME endpoint, which is a managed ACME server with a unique endpoint URL. After creation, ACME clients can use the endpoint URL to automate certificate issuance using the ACME protocol.</p>

        Args:
            idempotency_token (str, optional): <p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>
            authorization_behavior (capo_acm.types.acme_authorization_behavior.AcmeAuthorizationBehavior): <p>The authorization behavior for the ACME endpoint.</p>
            contact (capo_acm.types.acme_contact.AcmeContact, optional): <p>Specifies whether ACME clients must provide contact information during account registration.</p>
            certificate_authority (capo_acm.types.certificate_authority.CertificateAuthority): <p>The type of certificate authority to use for issuing certificates through this ACME endpoint.</p>
            tags (list[capo_acm.types.tag.Tag], optional): <p>One or more tags to associate with the ACME endpoint.</p>
            certificate_tags (list[capo_acm.types.tag.Tag], optional): <p>Tags to apply to certificates issued through this ACME endpoint.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service quota has been exceeded.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.create_acme_endpoint_request.CreateAcmeEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.create_acme_endpoint_response.CreateAcmeEndpointResponse"
        ]:
            import capo_acm._operations.certificate_manager.create_acme_endpoint

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.create_acme_endpoint.async_create_acme_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAcmeEndpoint")
        )
        input_: capo_acm.types.create_acme_endpoint_request.CreateAcmeEndpointRequest = {
            "authorization_behavior": authorization_behavior,
            "certificate_authority": certificate_authority,
        }
        if idempotency_token is None:
            idempotency_token = str(uuid.uuid4())
        input_["idempotency_token"] = idempotency_token
        if contact is not None:
            input_["contact"] = contact
        if tags is not None:
            input_["tags"] = tags
        if certificate_tags is not None:
            input_["certificate_tags"] = certificate_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_acme_external_account_binding(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        role_arn: "capo_acm.types.role_arn.RoleArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        idempotency_token: Optional[str] = None,
        expiration: Optional["capo_acm.types.expiration.Expiration"] = None,
        tags: Optional["capo_acm.types.tag_list.TagList"] = None,
    ) -> "capo_acm.types.create_acme_external_account_binding_response.CreateAcmeExternalAccountBindingResponse":
        """<p>Creates an external account binding (EAB) for an ACME endpoint. An EAB provides credentials that authorize an ACME client to register an account with the endpoint. Each EAB is associated with an IAM role that controls what certificate operations the ACME client can perform.</p>

        Args:
            idempotency_token (str, optional): <p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>
            role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role to associate with the external account binding.</p>
            expiration (capo_acm.types.expiration.Expiration, optional): <p>The expiration configuration for the external account binding.</p>
            tags (list[capo_acm.types.tag.Tag], optional): <p>One or more tags to associate with the external account binding.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service quota has been exceeded.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.create_acme_external_account_binding_request.CreateAcmeExternalAccountBindingRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.create_acme_external_account_binding_response.CreateAcmeExternalAccountBindingResponse"
        ]:
            import capo_acm._operations.certificate_manager.create_acme_external_account_binding

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.create_acme_external_account_binding.async_create_acme_external_account_binding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAcmeExternalAccountBinding")
        )
        input_: capo_acm.types.create_acme_external_account_binding_request.CreateAcmeExternalAccountBindingRequest = {
            "acme_endpoint_arn": acme_endpoint_arn,
            "role_arn": role_arn,
        }
        if idempotency_token is None:
            idempotency_token = str(uuid.uuid4())
        input_["idempotency_token"] = idempotency_token
        if expiration is not None:
            input_["expiration"] = expiration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_acme_domain_validation(
        self,
        *,
        acme_domain_validation_arn: "capo_acm.types.acme_domain_validation_arn.AcmeDomainValidationArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Deletes a domain validation. After deletion, the ACME endpoint can no longer issue certificates for the associated domain.</p>

        Args:
            acme_domain_validation_arn (str): <p>The Amazon Resource Name (ARN) of the ACME domain validation to delete.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.delete_acme_domain_validation_request.DeleteAcmeDomainValidationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.delete_acme_domain_validation

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.delete_acme_domain_validation.async_delete_acme_domain_validation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAcmeDomainValidation")
        )
        input_: capo_acm.types.delete_acme_domain_validation_request.DeleteAcmeDomainValidationRequest = {
            "acme_domain_validation_arn": acme_domain_validation_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_acme_endpoint(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Deletes an ACME endpoint. After deletion, the endpoint URL is no longer accessible and ACME clients cannot issue certificates through it. Any existing external account bindings and domain validations associated with the endpoint are also deleted.</p>

        Args:
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint to delete.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.delete_acme_endpoint_request.DeleteAcmeEndpointRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.delete_acme_endpoint

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.delete_acme_endpoint.async_delete_acme_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAcmeEndpoint")
        )
        input_: capo_acm.types.delete_acme_endpoint_request.DeleteAcmeEndpointRequest = {
            "acme_endpoint_arn": acme_endpoint_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_acme_external_account_binding(
        self,
        *,
        acme_external_account_binding_arn: "capo_acm.types.acme_external_account_binding_arn.AcmeExternalAccountBindingArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Deletes an external account binding. Previously fetched credentials for this binding will no longer be usable for account registration. A deleted binding cannot be recovered.</p>

        Args:
            acme_external_account_binding_arn (str): <p>The Amazon Resource Name (ARN) of the ACME external account binding to delete.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.delete_acme_external_account_binding_request.DeleteAcmeExternalAccountBindingRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.delete_acme_external_account_binding

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.delete_acme_external_account_binding.async_delete_acme_external_account_binding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAcmeExternalAccountBinding")
        )
        input_: capo_acm.types.delete_acme_external_account_binding_request.DeleteAcmeExternalAccountBindingRequest = {
            "acme_external_account_binding_arn": acme_external_account_binding_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Deletes a certificate and its associated private key. If this action succeeds, the certificate is not available for use by Amazon Web Services services integrated with ACM. Deleting a certificate is eventually consistent. The may be a short delay before the certificate no longer appears in the list that can be displayed by calling the <a>ListCertificates</a> action or be retrieved by calling the <a>GetCertificate</a> action.</p> <note> <p>You cannot delete an ACM certificate that is being used by another Amazon Web Services service. To delete a certificate that is in use, you must first remove the certificate association using the console or the CLI for the associated service.</p> <p>Deleting a certificate issued by a private certificate authority (CA) has no effect on the CA. You will continue to be charged for the CA until it is deleted. For more information, see <a href="https://docs.aws.amazon.com/privateca/latest/userguide/PCADeleteCA.html"> Deleting Your Private CA</a> in the <i>Private Certificate Authority User Guide</i>.</p> <p>You cannot delete a certificate with a <code>CertificateKeyPairOrigin</code> of <code>ACME</code>. ACM automatically deletes these certificates 1 year after they expire.</p> </note> <p>Deleting a certificate issued by a private certificate authority (CA) has no effect on the CA. You will continue to be charged for the CA until it is deleted. For more information, see <a href="https://docs.aws.amazon.com/privateca/latest/userguide/PCADeleteCA.html">Deleting your private CA</a> in the <i>Amazon Web Services Private Certificate Authority User Guide</i>.</p>

        Args:
            certificate_arn (str): <p>String that contains the ARN of the ACM certificate to be deleted. This must be of the form:</p> <p> <code>arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012</code> </p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a>.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.resource_in_use_exception.ResourceInUseException: <p>The certificate is in use by another Amazon Web Services service in the caller's account. Remove the association and try again.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.delete_certificate_request.DeleteCertificateRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.delete_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.delete_certificate.async_delete_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCertificate")
        )
        input_: capo_acm.types.delete_certificate_request.DeleteCertificateRequest = {
            "certificate_arn": certificate_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_member_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.member_certificate_arn.MemberCertificateArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> (
        "capo_acm.types.delete_member_certificate_output.DeleteMemberCertificateOutput"
    ):
        """Deletes an AWS Certificate Manager (ACM) certificate in a member account of the caller's organization. ACM applies the rules of its DeleteCertificate operation, including when it cannot delete a certificate. For details, see DeleteCertificate in the AWS Certificate Manager API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see RenewMemberCertificate.

        Args:
            certificate_arn (str): The ARN of the certificate to delete.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a certificate in a member account
            No AWS resource in account 444455556666 uses the certificate any longer.

            >>> await client.delete_member_certificate(certificate_arn='arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222')
            Delete a certificate that is still in use
            A load balancer in the member account still uses the certificate.

            >>> await client.delete_member_certificate(certificate_arn='arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.delete_member_certificate_input.DeleteMemberCertificateInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.delete_member_certificate_output.DeleteMemberCertificateOutput"
        ]:
            import capo_acm._operations.certificate_manager.delete_member_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.delete_member_certificate.async_delete_member_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteMemberCertificate")
        )
        input_: capo_acm.types.delete_member_certificate_input.DeleteMemberCertificateInput = {
            "certificate_arn": certificate_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_member_certificate_authority(
        self,
        *,
        certificate_authority_arn: "capo_acm.types.member_certificate_authority_arn.MemberCertificateAuthorityArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        permanent_deletion_time_in_days: Optional[int] = None,
    ) -> "capo_acm.types.delete_member_certificate_authority_output.DeleteMemberCertificateAuthorityOutput":
        """Deletes a private certificate authority (CA) in a member account of the caller's organization. AWS Private Certificate Authority (AWS Private CA) applies the rules of its DeleteCertificateAuthority operation, including which CA states can be deleted and how long a deleted CA can be restored. For details, see DeleteCertificateAuthority in the AWS Private CA API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see UpdateMemberCertificateAuthority.

        Args:
            certificate_authority_arn (str): The ARN of the certificate authority to delete.
            permanent_deletion_time_in_days (int, optional): How many days the deleted certificate authority can be restored, 7 to 30. If you omit it, AWS Private Certificate Authority (AWS Private CA) applies its default; see DeleteCertificateAuthority in the AWS Private CA API Reference.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a certificate authority in a member account
            The certificate authority is DISABLED and can be restored for 7 days.

            >>> await client.delete_member_certificate_authority(certificate_authority_arn='arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012', permanent_deletion_time_in_days=7)
            Delete a certificate authority that is still active
            AWS Private CA rejects the request because the certificate authority is ACTIVE.

            >>> await client.delete_member_certificate_authority(certificate_authority_arn='arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.delete_member_certificate_authority_input.DeleteMemberCertificateAuthorityInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.delete_member_certificate_authority_output.DeleteMemberCertificateAuthorityOutput"
        ]:
            import capo_acm._operations.certificate_manager.delete_member_certificate_authority

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.delete_member_certificate_authority.async_delete_member_certificate_authority(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteMemberCertificateAuthority")
        )
        input_: capo_acm.types.delete_member_certificate_authority_input.DeleteMemberCertificateAuthorityInput = {
            "certificate_authority_arn": certificate_authority_arn
        }
        if permanent_deletion_time_in_days is not None:
            input_["permanent_deletion_time_in_days"] = permanent_deletion_time_in_days

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_acme_account(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        account_url: str,
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.describe_acme_account_response.DescribeAcmeAccountResponse":
        """<p>Returns detailed metadata about the specified ACME account, including its status, public key thumbprint, and associated external account binding.</p>

        Args:
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>
            account_url (str): <p>The URL of the ACME account.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.describe_acme_account_request.DescribeAcmeAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.describe_acme_account_response.DescribeAcmeAccountResponse"
        ]:
            import capo_acm._operations.certificate_manager.describe_acme_account

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.describe_acme_account.async_describe_acme_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_acm.types.describe_acme_account_response.DescribeAcmeAccountResponse",
        ) -> dict[str, Any]:
            import capo_acm.types.describe_acme_account_response

            return capo_acm.types.describe_acme_account_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeAcmeAccount", redact_output=_redact_output),
        )
        input_: capo_acm.types.describe_acme_account_request.DescribeAcmeAccountRequest = {
            "acme_endpoint_arn": acme_endpoint_arn,
            "account_url": account_url,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_acme_domain_validation(
        self,
        *,
        acme_domain_validation_arn: "capo_acm.types.acme_domain_validation_arn.AcmeDomainValidationArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.describe_acme_domain_validation_response.DescribeAcmeDomainValidationResponse":
        """<p>Returns detailed metadata about the specified domain validation, including its status, domain scope, and DNS resource records required for validation.</p>

        Args:
            acme_domain_validation_arn (str): <p>The Amazon Resource Name (ARN) of the ACME domain validation.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.describe_acme_domain_validation_request.DescribeAcmeDomainValidationRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.describe_acme_domain_validation_response.DescribeAcmeDomainValidationResponse"
        ]:
            import capo_acm._operations.certificate_manager.describe_acme_domain_validation

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.describe_acme_domain_validation.async_describe_acme_domain_validation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAcmeDomainValidation")
        )
        input_: capo_acm.types.describe_acme_domain_validation_request.DescribeAcmeDomainValidationRequest = {
            "acme_domain_validation_arn": acme_domain_validation_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_acme_domain_validation_validated(
        self,
        *,
        acme_domain_validation_arn: "capo_acm.types.acme_domain_validation_arn.AcmeDomainValidationArn",
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 300,
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.describe_acme_domain_validation_response.DescribeAcmeDomainValidationResponse":
        """Wait until an ACME domain validation reaches a terminal validation state.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            acme_domain_validation_arn (str): <p>The Amazon Resource Name (ARN) of the ACME domain validation.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_acm.types.describe_acme_domain_validation_response.DescribeAcmeDomainValidationResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_acme_domain_validation(  # noqa: F841
                    config_overrides=config_overrides,
                    acme_domain_validation_arn=acme_domain_validation_arn,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("acme_domain_validation.status", op_output),
                "stringEquals",
                "VALID",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("acme_domain_validation.status", op_output),
                "stringEquals",
                "INVALID",
            ):
                raise WaiterFailedError(
                    "acme_domain_validation_validated",
                    "output AcmeDomainValidation.Status stringEquals INVALID (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("acme_domain_validation.status", op_output),
                "stringEquals",
                "VALIDATING",
            ):
                pass
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "acme_domain_validation_validated", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_acme_domain_validation_deleted(
        self,
        *,
        acme_domain_validation_arn: "capo_acm.types.acme_domain_validation_arn.AcmeDomainValidationArn",
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 300,
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> ServiceError:
        """Wait until an ACME domain validation has been deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            acme_domain_validation_arn (str): <p>The Amazon Resource Name (ARN) of the ACME domain validation.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_acm.types.describe_acme_domain_validation_response.DescribeAcmeDomainValidationResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_acme_domain_validation(  # noqa: F841
                    config_overrides=config_overrides,
                    acme_domain_validation_arn=acme_domain_validation_arn,
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search("acme_domain_validation.status", op_output),
                "stringEquals",
                "DELETING",
            ):
                pass
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError(
                    "acme_domain_validation_deleted", max_wait_time
                )
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def describe_acme_endpoint(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.describe_acme_endpoint_response.DescribeAcmeEndpointResponse":
        """<p>Returns detailed metadata about the specified ACME endpoint, including its status, URL, authorization behavior, and certificate authority configuration.</p>

        Args:
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.describe_acme_endpoint_request.DescribeAcmeEndpointRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.describe_acme_endpoint_response.DescribeAcmeEndpointResponse"
        ]:
            import capo_acm._operations.certificate_manager.describe_acme_endpoint

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.describe_acme_endpoint.async_describe_acme_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAcmeEndpoint")
        )
        input_: capo_acm.types.describe_acme_endpoint_request.DescribeAcmeEndpointRequest = {
            "acme_endpoint_arn": acme_endpoint_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_acme_endpoint_active(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 300,
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.describe_acme_endpoint_response.DescribeAcmeEndpointResponse":
        """Wait until an ACME endpoint has finished provisioning and is ACTIVE.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_acm.types.describe_acme_endpoint_response.DescribeAcmeEndpointResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_acme_endpoint(  # noqa: F841
                    config_overrides=config_overrides,
                    acme_endpoint_arn=acme_endpoint_arn,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("acme_endpoint.status", op_output),
                "stringEquals",
                "ACTIVE",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("acme_endpoint.status", op_output),
                "stringEquals",
                "FAILED",
            ):
                raise WaiterFailedError(
                    "acme_endpoint_active",
                    "output AcmeEndpoint.Status stringEquals FAILED (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("acme_endpoint.status", op_output),
                "stringEquals",
                "CREATING",
            ):
                pass
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("acme_endpoint_active", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_acme_endpoint_deleted(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        max_wait_time: float,
        min_delay: float = 5,
        max_delay: float = 300,
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> ServiceError:
        """Wait until an ACME endpoint has been deleted.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_acm.types.describe_acme_endpoint_response.DescribeAcmeEndpointResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_acme_endpoint(  # noqa: F841
                    config_overrides=config_overrides,
                    acme_endpoint_arn=acme_endpoint_arn,
                )
            except ServiceError as e:
                op_error = e
            if op_error is not None and op_error.code == "ResourceNotFoundException":
                return op_error
            elif op_output is not None and path_matches(
                jmespath.search("acme_endpoint.status", op_output),
                "stringEquals",
                "DELETING",
            ):
                pass
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("acme_endpoint_deleted", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def describe_acme_external_account_binding(
        self,
        *,
        acme_external_account_binding_arn: "capo_acm.types.acme_external_account_binding_arn.AcmeExternalAccountBindingArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.describe_acme_external_account_binding_response.DescribeAcmeExternalAccountBindingResponse":
        """<p>Returns detailed metadata about the specified external account binding, including the associated IAM role, expiration time, and usage history.</p>

        Args:
            acme_external_account_binding_arn (str): <p>The Amazon Resource Name (ARN) of the ACME external account binding.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.describe_acme_external_account_binding_request.DescribeAcmeExternalAccountBindingRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.describe_acme_external_account_binding_response.DescribeAcmeExternalAccountBindingResponse"
        ]:
            import capo_acm._operations.certificate_manager.describe_acme_external_account_binding

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.describe_acme_external_account_binding.async_describe_acme_external_account_binding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAcmeExternalAccountBinding")
        )
        input_: capo_acm.types.describe_acme_external_account_binding_request.DescribeAcmeExternalAccountBindingRequest = {
            "acme_external_account_binding_arn": acme_external_account_binding_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.describe_certificate_response.DescribeCertificateResponse":
        """<p>Returns detailed metadata about the specified ACM certificate.</p> <p>If you have just created a certificate using the <code>RequestCertificate</code> action, there is a delay of several seconds before you can retrieve information about it.</p>

        Args:
            certificate_arn (str): <p>The Amazon Resource Name (ARN) of the ACM certificate. The ARN must have the following form:</p> <p> <code>arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012</code> </p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a>.</p>

        Raises:
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.describe_certificate_request.DescribeCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.describe_certificate_response.DescribeCertificateResponse"
        ]:
            import capo_acm._operations.certificate_manager.describe_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.describe_certificate.async_describe_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeCertificate")
        )
        input_: capo_acm.types.describe_certificate_request.DescribeCertificateRequest = {
            "certificate_arn": certificate_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_certificate_validated(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        max_wait_time: float,
        min_delay: float = 60,
        max_delay: float = 120,
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.describe_certificate_response.DescribeCertificateResponse":
        """Wait for certificate_validated.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            certificate_arn (str): <p>The Amazon Resource Name (ARN) of the ACM certificate. The ARN must have the following form:</p> <p> <code>arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012</code> </p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a>.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_acm.types.describe_certificate_response.DescribeCertificateResponse | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_certificate(  # noqa: F841
                    config_overrides=config_overrides, certificate_arn=certificate_arn
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search(
                    "certificate.domain_validation_options[].validation_status",
                    op_output,
                ),
                "allStringEquals",
                "SUCCESS",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search(
                    "certificate.domain_validation_options[].validation_status",
                    op_output,
                ),
                "anyStringEquals",
                "PENDING_VALIDATION",
            ):
                pass
            elif op_output is not None and path_matches(
                jmespath.search("certificate.status", op_output),
                "stringEquals",
                "FAILED",
            ):
                raise WaiterFailedError(
                    "certificate_validated",
                    "output Certificate.Status stringEquals FAILED (state=failure)",
                )
            elif op_error is not None and op_error.code == "ResourceNotFoundException":
                raise WaiterFailedError(
                    "certificate_validated",
                    "errorType=ResourceNotFoundException (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("certificate_validated", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def export_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        passphrase: "capo_acm.types.passphrase_blob.PassphraseBlob",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.export_certificate_response.ExportCertificateResponse":
        """<p>Exports a private certificate issued by a private certificate authority (CA) or a public certificate for use anywhere. The exported file contains the certificate, the certificate chain, and the encrypted private key associated with the public key that is embedded in the certificate. For security, you must assign a passphrase for the private key when exporting it. </p> <p>For information about exporting and formatting a certificate using the ACM console or CLI, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/export-private.html">Export a private certificate</a> and <a href="https://docs.aws.amazon.com/acm/latest/userguide/export-public-certificate">Export a public certificate</a>.</p> <note> <p>ACM public certificates created prior to June 17, 2025 cannot be exported.</p> </note>

        Args:
            certificate_arn (str): <p>An Amazon Resource Name (ARN) of the issued certificate. This must be of the form:</p> <p> <code>arn:aws:acm:region:account:certificate/12345678-1234-1234-1234-123456789012</code> </p>
            passphrase (bytes): <p>Passphrase to associate with the encrypted exported private key. </p> <note> <p>When creating your passphrase, you can use any ASCII character except #, $, or %.</p> </note> <p>If you want to later decrypt the private key, you must have the passphrase. You can use the following OpenSSL command to decrypt a private key. After entering the command, you are prompted for the passphrase.</p> <p> <code>openssl rsa -in encrypted_key.pem -out decrypted_key.pem</code> </p>

        Raises:
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.request_in_progress_exception.RequestInProgressException: <p>The certificate request is in process and the certificate in your account has not yet been issued.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.export_certificate_request.ExportCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.export_certificate_response.ExportCertificateResponse"
        ]:
            import capo_acm._operations.certificate_manager.export_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.export_certificate.async_export_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_acm.types.export_certificate_request.ExportCertificateRequest",
        ) -> dict[str, Any]:
            import capo_acm.types.export_certificate_request

            return capo_acm.types.export_certificate_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_acm.types.export_certificate_response.ExportCertificateResponse",
        ) -> dict[str, Any]:
            import capo_acm.types.export_certificate_response

            return capo_acm.types.export_certificate_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ExportCertificate",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_acm.types.export_certificate_request.ExportCertificateRequest = {
            "certificate_arn": certificate_arn,
            "passphrase": passphrase,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_account_configuration(
        self, *, config_overrides: Optional[AsyncACMClientConfig] = None
    ) -> "capo_acm.types.get_account_configuration_response.GetAccountConfigurationResponse":
        """<p>Returns the account configuration options associated with an Amazon Web Services account.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[None]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.get_account_configuration_response.GetAccountConfigurationResponse"
        ]:
            import capo_acm._operations.certificate_manager.get_account_configuration

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.get_account_configuration.async_get_account_configuration(
                req.options
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccountConfiguration")
        )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=None, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_acme_external_account_binding_credentials(
        self,
        *,
        acme_external_account_binding_arn: "capo_acm.types.acme_external_account_binding_arn.AcmeExternalAccountBindingArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.get_acme_external_account_binding_credentials_response.GetAcmeExternalAccountBindingCredentialsResponse":
        """<p>Retrieves the key ID and MAC key credentials for an external account binding. These credentials are used by ACME clients during account registration to bind to the endpoint.</p>

        Args:
            acme_external_account_binding_arn (str): <p>The Amazon Resource Name (ARN) of the ACME external account binding.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.get_acme_external_account_binding_credentials_request.GetAcmeExternalAccountBindingCredentialsRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.get_acme_external_account_binding_credentials_response.GetAcmeExternalAccountBindingCredentialsResponse"
        ]:
            import capo_acm._operations.certificate_manager.get_acme_external_account_binding_credentials

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.get_acme_external_account_binding_credentials.async_get_acme_external_account_binding_credentials(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_acm.types.get_acme_external_account_binding_credentials_response.GetAcmeExternalAccountBindingCredentialsResponse",
        ) -> dict[str, Any]:
            import capo_acm.types.get_acme_external_account_binding_credentials_response

            return capo_acm.types.get_acme_external_account_binding_credentials_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetAcmeExternalAccountBindingCredentials", redact_output=_redact_output
            ),
        )
        input_: capo_acm.types.get_acme_external_account_binding_credentials_request.GetAcmeExternalAccountBindingCredentialsRequest = {
            "acme_external_account_binding_arn": acme_external_account_binding_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.get_certificate_response.GetCertificateResponse":
        """<p>Retrieves a certificate and its certificate chain. The certificate may be either a public or private certificate issued using the ACM <code>RequestCertificate</code> action, or a certificate imported into ACM using the <code>ImportCertificate</code> action. The chain consists of the certificate of the issuing CA and the intermediate certificates of any other subordinate CAs. All of the certificates are base64 encoded. You can use <a href="https://wiki.openssl.org/index.php/Command_Line_Utilities">OpenSSL</a> to decode the certificates and inspect individual fields.</p>

        Args:
            certificate_arn (str): <p>String that contains a certificate ARN in the following format:</p> <p> <code>arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012</code> </p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a>.</p>

        Raises:
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.request_in_progress_exception.RequestInProgressException: <p>The certificate request is in process and the certificate in your account has not yet been issued.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.get_certificate_request.GetCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.get_certificate_response.GetCertificateResponse"
        ]:
            import capo_acm._operations.certificate_manager.get_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.get_certificate.async_get_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCertificate")
        )
        input_: capo_acm.types.get_certificate_request.GetCertificateRequest = {
            "certificate_arn": certificate_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_inventory_configuration(
        self, *, config_overrides: Optional[AsyncACMClientConfig] = None
    ) -> "capo_acm.types.get_inventory_configuration_output.GetInventoryConfigurationOutput":
        """Returns the organization's configuration for Certificate inventory for organizations. The certificate inventory is the set of certificates observed in the organization's accounts. The configuration says which Regions and accounts are collected, how long data is kept, and whether collection is on. It also shows how far setup has progressed, the organization's AWS Certificate Manager (ACM) plan (Essentials or Pro), and whether Certificate actions for organizations are on. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. Before the first PutInventoryConfiguration call, the operation returns ResourceNotFoundException.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get the inventory configuration
            Collection is on for every Region and for every account except one. Data is kept for 180 days. Expiry notifications go weekly to an Amazon SNS topic, starting 30 days before a certificate expires. The latest notification was delivered.

            >>> await client.get_inventory_configuration()
            Get the configuration while the ACM plan is scheduled to end
            The organization is on the Pro plan, and the plan is scheduled to end on December 1, 2026. The plan stays in effect until then. After that, the configuration has no InventoryTierConfiguration.

            >>> await client.get_inventory_configuration()
            Get the configuration while a new ACM plan is being applied
            PutInventoryConfiguration requested the Pro plan a few seconds ago. The plan is PENDING until it takes effect, usually within seconds.

            >>> await client.get_inventory_configuration()
            Get the configuration before inventory is set up
            The organization has never called PutInventoryConfiguration.

            >>> await client.get_inventory_configuration()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.get_inventory_configuration_input.GetInventoryConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.get_inventory_configuration_output.GetInventoryConfigurationOutput"
        ]:
            import capo_acm._operations.certificate_manager.get_inventory_configuration

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.get_inventory_configuration.async_get_inventory_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetInventoryConfiguration")
        )
        input_: capo_acm.types.get_inventory_configuration_input.GetInventoryConfigurationInput = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_inventory_insights(
        self,
        *,
        requested_aggregates: "capo_acm.types.inventory_aggregate_request_list.InventoryAggregateRequestList",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.get_inventory_insights_output.GetInventoryInsightsOutput":
        """Returns certificate counts from Certificate inventory for organizations, broken down by the requested aggregates. The certificate inventory is the set of certificates observed in the organization's accounts. An aggregate groups the count by one property, such as Region or key algorithm. Every aggregate except EXPIRY_WINDOW is ranked: it lists groups largest first and omits empty groups. The counts are precomputed, so the response and each aggregate result carry their own UpdatedAt, which can be earlier than the request. For a count under any other filter, use SearchInventory, whose TotalCount is computed at query time. Each aggregate is computed on its own, so one aggregate can be FAILED while the others are COMPLETE. Before the first PutInventoryConfiguration call, and while ProvisioningStatus is ENABLING, the counts might not be computed yet. Until they are, CertificateCount is 0 and UpdatedAt is absent. Ranked aggregates are COMPLETE with an empty Groups list. EXPIRY_WINDOW is FAILED until the first daily EXPIRY_WINDOW computation has run. While Status is DISABLED, retained data is served until retention removes it. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. GetInventoryInsights does not return ResourceNotFoundException. Before the first PutInventoryConfiguration call, only the management account can call it; a delegated administrator receives AccessDeniedException. A repeated aggregate returns ValidationException. An entry that selects no aggregate, or more than one, also returns ValidationException.

        Args:
            requested_aggregates (list[capo_acm.types.inventory_aggregate_request.InventoryAggregateRequest]): The aggregates to return, 0 to 25 entries. CertificateCount is always returned and needs no entry, so an empty list returns CertificateCount with an empty Aggregates list. Each aggregate can appear at most once. A repeated aggregate, or an aggregate the service does not support, returns ValidationException.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Summarize certificate expiry, issuance type, and usage across the organization
            The counts are precomputed, so UpdatedAt can be earlier than the request. EXPIRY_WINDOW is computed once a day, so it can be older than the other aggregates. EXPIRY_WINDOW returns all six groups, including the empty 0 to 7 day group. Its counts sum to CertificateCount. ISSUANCE_TYPE and IN_USE list only non-empty groups, largest first.

            >>> await client.get_inventory_insights(requested_aggregates=[{'ExpiryWindow': {}}, {'IssuanceType': {}}, {'InUse': {}}])
            Count certificates by their highest open finding severity
            HIGHEST_FINDING_SEVERITY lists only non-empty groups, largest first, with ties ordered by Value. Twenty certificates have not had their findings evaluated yet. They are counted in NOT_EVALUATED, so the groups sum to CertificateCount.

            >>> await client.get_inventory_insights(requested_aggregates=[{'HighestFindingSeverity': {}}])
            Count certificates by highest open finding severity for each certificate type
            GroupBy CERTIFICATE_TYPE adds CertificateTypeGroups, ordered alphabetically by CertificateType value. Each type's severity groups are ranked like Groups. Groups still counts all types together. Four certificates have not had their findings evaluated yet: one IMPORTED, one PRIVATE_TLS, and two PUBLIC_TLS certificates. They are counted in NOT_EVALUATED, both in Groups and in their type's groups, so each type's groups sum to its CertificateCount.

            >>> await client.get_inventory_insights(requested_aggregates=[{'HighestFindingSeverity': {'GroupBy': 'CERTIFICATE_TYPE'}}])
            Read insights before the first EXPIRY_WINDOW computation
            The inventory was enabled just now, and no counts have been computed, so CertificateCount is 0 and UpdatedAt is absent. The first daily EXPIRY_WINDOW computation has not run, so EXPIRY_WINDOW is FAILED with no Groups and no UpdatedAt. REGION is COMPLETE with an empty Groups list, because no certificate has been counted yet.

            >>> await client.get_inventory_insights(requested_aggregates=[{'ExpiryWindow': {}}, {'Region': {}}])
            Request the same aggregate twice
            The second entry repeats ISSUANCE_TYPE, so the request is rejected and names the repeated entry.

            >>> await client.get_inventory_insights(requested_aggregates=[{'IssuanceType': {}}, {'IssuanceType': {}}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.get_inventory_insights_input.GetInventoryInsightsInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.get_inventory_insights_output.GetInventoryInsightsOutput"
        ]:
            import capo_acm._operations.certificate_manager.get_inventory_insights

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.get_inventory_insights.async_get_inventory_insights(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetInventoryInsights")
        )
        input_: capo_acm.types.get_inventory_insights_input.GetInventoryInsightsInput = {
            "requested_aggregates": requested_aggregates
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def import_certificate(
        self,
        *,
        certificate: "capo_acm.types.certificate_body_blob.CertificateBodyBlob",
        private_key: "capo_acm.types.private_key_blob.PrivateKeyBlob",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        certificate_arn: Optional["capo_acm.types.arn.Arn"] = None,
        certificate_chain: Optional[
            "capo_acm.types.certificate_chain_blob.CertificateChainBlob"
        ] = None,
        tags: Optional["capo_acm.types.tag_list.TagList"] = None,
    ) -> "capo_acm.types.import_certificate_response.ImportCertificateResponse":
        r"""<p>Imports a certificate into Certificate Manager (ACM) to use with services that are integrated with ACM. Note that <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-services.html">integrated services</a> allow only certificate types and keys they support to be associated with their resources. Further, their support differs depending on whether the certificate is imported into IAM or into ACM. For more information, see the documentation for each service. For more information about importing certificates into ACM, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html">Importing Certificates</a> in the <i>Certificate Manager User Guide</i>. </p> <note> <p>ACM does not provide <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html">managed renewal</a> for certificates that you import.</p> </note> <p>Note the following guidelines when importing third party certificates:</p> <ul> <li> <p>You must enter the private key that matches the certificate you are importing.</p> </li> <li> <p>The private key must be unencrypted. You cannot import a private key that is protected by a password or a passphrase.</p> </li> <li> <p>The private key must be no larger than 5 KB (5,120 bytes).</p> </li> <li> <p>The certificate, private key, and certificate chain must be PEM-encoded.</p> </li> <li> <p>The current time must be between the <code>Not Before</code> and <code>Not After</code> certificate fields.</p> </li> <li> <p>The <code>Issuer</code> field must not be empty.</p> </li> <li> <p>The OCSP authority URL, if present, must not exceed 1000 characters.</p> </li> <li> <p>To import a new certificate, omit the <code>CertificateArn</code> argument. Include this argument only when you want to replace a previously imported certificate.</p> </li> <li> <p>When you import a certificate by using the CLI, you must specify the certificate, the certificate chain, and the private key by their file names preceded by <code>fileb://</code>. For example, you can specify a certificate saved in the <code>C:\temp</code> folder as <code>fileb://C:\temp\certificate_to_import.pem</code>. If you are making an HTTP or HTTPS Query request, include these arguments as BLOBs. </p> </li> <li> <p>When you import a certificate by using an SDK, you must specify the certificate, the certificate chain, and the private key files in the manner required by the programming language you're using. </p> </li> <li> <p>The cryptographic algorithm of an imported certificate must match the algorithm of the signing CA. For example, if the signing CA key type is RSA, then the certificate key type must also be RSA.</p> </li> </ul> <p>This operation returns the <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Name (ARN)</a> of the imported certificate.</p>

        Args:
            certificate_arn (str, optional): <p>The <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Name (ARN)</a> of an imported certificate to replace. To import a new certificate, omit this field. </p>
            certificate (bytes): <p>The certificate to import.</p>
            private_key (bytes): <p>The private key that matches the public key in the certificate.</p>
            certificate_chain (bytes, optional): <p>The PEM encoded certificate chain.</p>
            tags (list[capo_acm.types.tag.Tag], optional): <p>One or more resource tags to associate with the imported certificate. </p> <p>Note: You cannot apply tags when reimporting a certificate.</p>

        Raises:
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter was invalid.</p>
            capo_acm.errors.invalid_tag_exception.InvalidTagException: <p>One or both of the values that make up the key-value pair is not valid. For example, you cannot specify a tag value that begins with <code>aws:</code>.</p>
            capo_acm.errors.limit_exceeded_exception.LimitExceededException: <p>An ACM quota has been exceeded.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.tag_policy_exception.TagPolicyException: <p>A specified tag did not comply with an existing tag policy and was rejected.</p>
            capo_acm.errors.too_many_tags_exception.TooManyTagsException: <p>The request contains too many tags. Try the request again with fewer tags.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.import_certificate_request.ImportCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.import_certificate_response.ImportCertificateResponse"
        ]:
            import capo_acm._operations.certificate_manager.import_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.import_certificate.async_import_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_acm.types.import_certificate_request.ImportCertificateRequest",
        ) -> dict[str, Any]:
            import capo_acm.types.import_certificate_request

            return capo_acm.types.import_certificate_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ImportCertificate", redact_input=_redact_input),
        )
        input_: capo_acm.types.import_certificate_request.ImportCertificateRequest = {
            "certificate": certificate,
            "private_key": private_key,
        }
        if certificate_arn is not None:
            input_["certificate_arn"] = certificate_arn
        if certificate_chain is not None:
            input_["certificate_chain"] = certificate_chain
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_acme_accounts(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_acm.types.list_acme_accounts_response.ListAcmeAccountsResponse":
        """<p>Retrieves a list of ACME accounts registered with the specified ACME endpoint. ACME accounts are created when clients use external account binding credentials to register.</p>

        Args:
            next_token (str, optional): <p>A token for pagination.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_acme_accounts_request.ListAcmeAccountsRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_acme_accounts_response.ListAcmeAccountsResponse"
        ]:
            import capo_acm._operations.certificate_manager.list_acme_accounts

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_acme_accounts.async_list_acme_accounts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_acm.types.list_acme_accounts_response.ListAcmeAccountsResponse",
        ) -> dict[str, Any]:
            import capo_acm.types.list_acme_accounts_response

            return capo_acm.types.list_acme_accounts_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAcmeAccounts", redact_output=_redact_output),
        )
        input_: capo_acm.types.list_acme_accounts_request.ListAcmeAccountsRequest = {
            "acme_endpoint_arn": acme_endpoint_arn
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

    async def iter_list_acme_accounts(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_acm.types.acme_account_summary.AcmeAccountSummary]":
        _token = next_token
        while True:
            _response = await self.list_acme_accounts(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                acme_endpoint_arn=acme_endpoint_arn,
            )
            _page = _resolve_path(_response, ("acme_accounts",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_acme_domain_validations(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_acm.types.list_acme_domain_validations_response.ListAcmeDomainValidationsResponse":
        """<p>Retrieves a list of domain validations for the specified ACME endpoint.</p>

        Args:
            next_token (str, optional): <p>A token for pagination.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_acme_domain_validations_request.ListAcmeDomainValidationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_acme_domain_validations_response.ListAcmeDomainValidationsResponse"
        ]:
            import capo_acm._operations.certificate_manager.list_acme_domain_validations

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_acme_domain_validations.async_list_acme_domain_validations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAcmeDomainValidations")
        )
        input_: capo_acm.types.list_acme_domain_validations_request.ListAcmeDomainValidationsRequest = {
            "acme_endpoint_arn": acme_endpoint_arn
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

    async def iter_list_acme_domain_validations(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_acm.types.acme_domain_validation_summary.AcmeDomainValidationSummary]":
        _token = next_token
        while True:
            _response = await self.list_acme_domain_validations(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                acme_endpoint_arn=acme_endpoint_arn,
            )
            _page = _resolve_path(_response, ("acme_domain_validations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_acme_endpoints(
        self,
        *,
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_acm.types.list_acme_endpoints_response.ListAcmeEndpointsResponse":
        """<p>Retrieves a list of ACME endpoints in your account. Use this operation to view all configured ACME endpoints and their current status.</p>

        Args:
            next_token (str, optional): <p>A token for pagination.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_acme_endpoints_request.ListAcmeEndpointsRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_acme_endpoints_response.ListAcmeEndpointsResponse"
        ]:
            import capo_acm._operations.certificate_manager.list_acme_endpoints

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_acme_endpoints.async_list_acme_endpoints(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAcmeEndpoints")
        )
        input_: capo_acm.types.list_acme_endpoints_request.ListAcmeEndpointsRequest = {}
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

    async def iter_list_acme_endpoints(
        self,
        *,
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_acm.types.acme_endpoint_summary.AcmeEndpointSummary]":
        _token = next_token
        while True:
            _response = await self.list_acme_endpoints(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("acme_endpoints",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_acme_external_account_bindings(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "capo_acm.types.list_acme_external_account_bindings_response.ListAcmeExternalAccountBindingsResponse":
        """<p>Retrieves a list of external account bindings for the specified ACME endpoint.</p>

        Args:
            next_token (str, optional): <p>A token for pagination.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_acme_external_account_bindings_request.ListAcmeExternalAccountBindingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_acme_external_account_bindings_response.ListAcmeExternalAccountBindingsResponse"
        ]:
            import capo_acm._operations.certificate_manager.list_acme_external_account_bindings

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_acme_external_account_bindings.async_list_acme_external_account_bindings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAcmeExternalAccountBindings")
        )
        input_: capo_acm.types.list_acme_external_account_bindings_request.ListAcmeExternalAccountBindingsRequest = {
            "acme_endpoint_arn": acme_endpoint_arn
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

    async def iter_list_acme_external_account_bindings(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional[str] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_acm.types.acme_external_account_binding_summary.AcmeExternalAccountBindingSummary]":
        _token = next_token
        while True:
            _response = await self.list_acme_external_account_bindings(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                acme_endpoint_arn=acme_endpoint_arn,
            )
            _page = _resolve_path(_response, ("external_account_bindings",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_certificate_domain_validations(
        self,
        *,
        certificate_arn: "capo_acm.types.certificate_arn.CertificateArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional["capo_acm.types.next_token.NextToken"] = None,
        max_items: Optional["capo_acm.types.max_items.MaxItems"] = None,
    ) -> "capo_acm.types.list_certificate_domain_validations_response.ListCertificateDomainValidationsResponse":
        """<p>Returns per-domain validation summaries for an ACM certificate. Each summary includes the domain name, the active validation configuration, and the requested validation configuration when a validation method migration is in progress. You can use the results to monitor the progress of an email-to-DNS validation migration and to retrieve the CNAME records required for DNS validation.</p>

        Args:
            certificate_arn (str): <p>The Amazon Resource Name (ARN) of the certificate for which to list domain validation summaries.</p>
            next_token (str, optional): <p>A token returned by a previous call to <code>ListCertificateDomainValidations</code>. If the number of results exceeds <code>MaxItems</code>, use this token to retrieve the next page of results.</p>
            max_items (int, optional): <p>The maximum number of domain validation summaries to return. If you don't specify a value, the default is 1000.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.invalid_args_exception.InvalidArgsException: <p>One or more of request parameters specified is not valid.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_certificate_domain_validations_request.ListCertificateDomainValidationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_certificate_domain_validations_response.ListCertificateDomainValidationsResponse"
        ]:
            import capo_acm._operations.certificate_manager.list_certificate_domain_validations

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_certificate_domain_validations.async_list_certificate_domain_validations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCertificateDomainValidations")
        )
        input_: capo_acm.types.list_certificate_domain_validations_request.ListCertificateDomainValidationsRequest = {
            "certificate_arn": certificate_arn
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_items is not None:
            input_["max_items"] = max_items

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_certificate_domain_validations(
        self,
        *,
        certificate_arn: "capo_acm.types.certificate_arn.CertificateArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        next_token: Optional["capo_acm.types.next_token.NextToken"] = None,
        max_items: Optional["capo_acm.types.max_items.MaxItems"] = None,
    ) -> "AsyncIterator[capo_acm.types.domain_validation_summary.DomainValidationSummary]":
        _token = next_token
        while True:
            _response = await self.list_certificate_domain_validations(
                config_overrides=config_overrides,
                certificate_arn=certificate_arn,
                next_token=_token,
                max_items=max_items,
            )
            _page = _resolve_path(_response, ("domain_validation_summary_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_certificates(
        self,
        *,
        config_overrides: Optional[AsyncACMClientConfig] = None,
        certificate_statuses: Optional[
            "capo_acm.types.certificate_statuses.CertificateStatuses"
        ] = None,
        certificate_key_pair_origins: Optional[
            "capo_acm.types.certificate_key_pair_origins.CertificateKeyPairOrigins"
        ] = None,
        root_hierarchy_types: Optional[
            "capo_acm.types.root_hierarchy_types.RootHierarchyTypes"
        ] = None,
        includes: Optional["capo_acm.types.filters.Filters"] = None,
        next_token: Optional["capo_acm.types.next_token.NextToken"] = None,
        max_items: Optional["capo_acm.types.max_items.MaxItems"] = None,
        sort_by: Optional["capo_acm.types.sort_by.SortBy"] = None,
        sort_order: Optional["capo_acm.types.sort_order.SortOrder"] = None,
    ) -> "capo_acm.types.list_certificates_response.ListCertificatesResponse":
        """<p>Retrieves a list of certificate ARNs and domain names. You can request that only certificates that match a specific status be listed. You can also filter by specific attributes of the certificate. Default filtering returns only <code>RSA_2048</code> certificates. For more information, see <a>Filters</a>.</p> <note> <p>By default, this action does not return certificates with a <code>CertificateKeyPairOrigin</code> of <code>ACME</code>. To include ACME certificates, specify <code>ACME</code> in the <code>CertificateKeyPairOrigins</code> filter.</p> </note> <note> <p>By default, this action does not return certificates with a <code>RootHierarchyType</code> of <code>N2_AMAZON_MANAGED</code> or <code>N2_SFG2_AMAZON_MANAGED</code>. To list only Amazon N2 certificates, specify one or both of these values in the <code>RootHierarchyTypes</code> filter.</p> </note>

        Args:
            certificate_statuses (list[capo_acm.types.certificate_status.CertificateStatus], optional): <p>Filter the certificate list by status value.</p>
            certificate_key_pair_origins (list[capo_acm.types.certificate_key_pair_origin.CertificateKeyPairOrigin], optional): <p>Filter the certificate list by certificate key pair origin. Specify one or more <code>CertificateKeyPairOrigin</code> values. Default filtering returns only certificates with key pair origin of <code>AWS_MANAGED</code> and <code>CUSTOMER_PROVIDED</code>.</p>
            root_hierarchy_types (list[capo_acm.types.root_hierarchy_type.RootHierarchyType], optional): <p>Filter the certificate list by root hierarchy type. Specify one or more <code>RootHierarchyType</code> values. By default, this action does not return certificates with a <code>RootHierarchyType</code> of <code>N2_AMAZON_MANAGED</code> or <code>N2_SFG2_AMAZON_MANAGED</code>. To list only Amazon N2 certificates, specify one or both of these values in the <code>RootHierarchyTypes</code> filter.</p>
            includes (capo_acm.types.filters.Filters, optional): <p>Filter the certificate list. For more information, see the <a>Filters</a> structure.</p>
            next_token (str, optional): <p>Use this parameter only when paginating results and only in a subsequent request after you receive a response with truncated results. Set it to the value of <code>NextToken</code> from the response you just received.</p>
            max_items (int, optional): <p>Use this parameter when paginating results to specify the maximum number of items to return in the response. If additional items exist beyond the number you specify, the <code>NextToken</code> element is sent in the response. Use this <code>NextToken</code> value in a subsequent request to retrieve additional items.</p>
            sort_by (capo_acm.types.sort_by.SortBy, optional): <p>Specifies the field to sort results by. If you specify <code>SortBy</code>, you must also specify <code>SortOrder</code>.</p>
            sort_order (capo_acm.types.sort_order.SortOrder, optional): <p>Specifies the order of sorted results. If you specify <code>SortOrder</code>, you must also specify <code>SortBy</code>.</p>

        Raises:
            capo_acm.errors.invalid_args_exception.InvalidArgsException: <p>One or more of request parameters specified is not valid.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_certificates_request.ListCertificatesRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_certificates_response.ListCertificatesResponse"
        ]:
            import capo_acm._operations.certificate_manager.list_certificates

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_certificates.async_list_certificates(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCertificates")
        )
        input_: capo_acm.types.list_certificates_request.ListCertificatesRequest = {}
        if certificate_statuses is not None:
            input_["certificate_statuses"] = certificate_statuses
        if certificate_key_pair_origins is not None:
            input_["certificate_key_pair_origins"] = certificate_key_pair_origins
        if root_hierarchy_types is not None:
            input_["root_hierarchy_types"] = root_hierarchy_types
        if includes is not None:
            input_["includes"] = includes
        if next_token is not None:
            input_["next_token"] = next_token
        if max_items is not None:
            input_["max_items"] = max_items
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if sort_order is not None:
            input_["sort_order"] = sort_order

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_certificates(
        self,
        *,
        config_overrides: Optional[AsyncACMClientConfig] = None,
        certificate_statuses: Optional[
            "capo_acm.types.certificate_statuses.CertificateStatuses"
        ] = None,
        certificate_key_pair_origins: Optional[
            "capo_acm.types.certificate_key_pair_origins.CertificateKeyPairOrigins"
        ] = None,
        root_hierarchy_types: Optional[
            "capo_acm.types.root_hierarchy_types.RootHierarchyTypes"
        ] = None,
        includes: Optional["capo_acm.types.filters.Filters"] = None,
        next_token: Optional["capo_acm.types.next_token.NextToken"] = None,
        max_items: Optional["capo_acm.types.max_items.MaxItems"] = None,
        sort_by: Optional["capo_acm.types.sort_by.SortBy"] = None,
        sort_order: Optional["capo_acm.types.sort_order.SortOrder"] = None,
    ) -> "AsyncIterator[capo_acm.types.certificate_summary.CertificateSummary]":
        _token = next_token
        while True:
            _response = await self.list_certificates(
                config_overrides=config_overrides,
                certificate_statuses=certificate_statuses,
                certificate_key_pair_origins=certificate_key_pair_origins,
                root_hierarchy_types=root_hierarchy_types,
                includes=includes,
                next_token=_token,
                max_items=max_items,
                sort_by=sort_by,
                sort_order=sort_order,
            )
            _page = _resolve_path(_response, ("certificate_summary_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_inventory_findings(
        self,
        *,
        certificate_identifier: "capo_acm.types.content_hash_identifier.ContentHashIdentifier",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        severity: Optional["capo_acm.types.finding_severity.FindingSeverity"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_acm.types.list_inventory_findings_output.ListInventoryFindingsOutput":
        """Lists the open findings for one certificate. Returns one page of findings and the total number of findings. A finding says that a certificate series has a problem you can fix, and how severe it is. A series is the set of certificates that one AWS Certificate Manager (ACM) certificate holds across renewals and reimports. A certificate's findings are the open findings of every series in which it is a current certificate. A rule that passes or does not apply produces no finding, so a certificate with no problems returns an empty list. Findings are sorted by severity, highest first, and then by RuleId in alphabetical order. Ties are broken in a fixed order that is unique to each finding, so paging returns every finding at least once. A finding can change while you page, for example when its severity rises. Then it is returned again, with its new values, at the top of a later page. Its FindingId does not change, so you can replace the copy you already have. To read the next page, repeat the request with the NextToken from the previous response. Keep the same CertificateIdentifier and Severity. A NextToken from a request with a different CertificateIdentifier or Severity returns ValidationException. Every response also reports the certificate's HighestFindingSeverity. It is NOT_EVALUATED until the certificate's findings have been evaluated. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. The operation returns ResourceNotFoundException in two cases, each with its own message: - The inventory is not configured: no PutInventoryConfiguration call has run. - The inventory has no certificate with the identifier. Do not match on the message to tell the cases apart. GetInventoryConfiguration says whether the inventory is configured. Before the first PutInventoryConfiguration call, only the management account can call it; a delegated administrator receives AccessDeniedException.

        Args:
            certificate_identifier (str): The identifier of the certificate whose findings to list, as SearchInventory returns it.
            severity (capo_acm.types.finding_severity.FindingSeverity, optional): Return only findings of this severity. Omit it to return findings of every severity.
            max_results (int, optional): The maximum number of findings to return, 1 to 100. Defaults to 25.
            next_token (str, optional): The NextToken from the previous response, to read the next page.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the findings of a certificate
            ACM has not renewed the exported certificate. The inventory cannot observe where an exported certificate is used.

            >>> await client.list_inventory_findings(certificate_identifier='38fdac0e1a578bcf38ca654a0d2722da2dfe9bc6b77d803ee20218f9025d0883')
            List the findings of a healthy certificate
            Every rule that applies to the certificate passes.

            >>> await client.list_inventory_findings(certificate_identifier='5b2d8e1f4a7c0936d2e5f8b1a4c7d0e3f6a9b2c5d8e1f4a7b0c3d6e9f2a5b8c1')
            List the findings of a certificate the inventory has not observed
            No certificate in the organization's inventory has this identifier.

            >>> await client.list_inventory_findings(certificate_identifier='9c1e4b7a2d5f8036e9b2c5f8a1d4e7b0c3f6a9d2e5b8c1f4a7d0e3b6c9f2a5d8')
            Continue with a token from another severity
            The NextToken came from a request for HIGH findings, and this request asks for CRITICAL findings.

            >>> await client.list_inventory_findings(certificate_identifier='38fdac0e1a578bcf38ca654a0d2722da2dfe9bc6b77d803ee20218f9025d0883', severity='CRITICAL', next_token='AAEXAMPLENextTokenFindings1111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_inventory_findings_input.ListInventoryFindingsInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_inventory_findings_output.ListInventoryFindingsOutput"
        ]:
            import capo_acm._operations.certificate_manager.list_inventory_findings

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_inventory_findings.async_list_inventory_findings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListInventoryFindings")
        )
        input_: capo_acm.types.list_inventory_findings_input.ListInventoryFindingsInput = {
            "certificate_identifier": certificate_identifier
        }
        if severity is not None:
            input_["severity"] = severity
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

    async def iter_list_inventory_findings(
        self,
        *,
        certificate_identifier: "capo_acm.types.content_hash_identifier.ContentHashIdentifier",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        severity: Optional["capo_acm.types.finding_severity.FindingSeverity"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_acm.types.inventory_finding.InventoryFinding]":
        _token = next_token
        while True:
            _response = await self.list_inventory_findings(
                config_overrides=config_overrides,
                certificate_identifier=certificate_identifier,
                severity=severity,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("findings",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_inventory_related_resources(
        self,
        *,
        certificate_identifier: "capo_acm.types.content_hash_identifier.ContentHashIdentifier",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_acm.types.list_inventory_related_resources_output.ListInventoryRelatedResourcesOutput":
        """Lists the resources that one certificate maps to: AWS Certificate Manager certificates, AWS Private Certificate Authority (AWS Private CA) certificates, and AWS Private CA certificate authorities. Returns one page of related resources and the total number of related resources. Related resources are sorted by ResourceArn, in ascending order. To read the next page, repeat the request with the NextToken from the previous response and the same CertificateIdentifier. A NextToken from a request for a different certificate returns ValidationException. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. The operation returns ResourceNotFoundException before the first PutInventoryConfiguration call. Until then, only the management account can call it; a delegated administrator receives AccessDeniedException. It also returns ResourceNotFoundException when the inventory has no certificate with the identifier.

        Args:
            certificate_identifier (str): The identifier of the certificate whose related resources to list, as SearchInventory returns it.
            max_results (int, optional): The maximum number of related resources to return, 1 to 100. Defaults to 25.
            next_token (str, optional): The NextToken from the previous response, to read the next page.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the resources a certificate maps to
            The certificate is the one an ACM certificate holds now. The inventory last read the ACM certificate on November 2, 2026.

            >>> await client.list_inventory_related_resources(certificate_identifier='3f8a2c1d9b7e6f504a3c2b1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e91')
            Continue with a token from another certificate
            The NextToken came from a request for a different certificate.

            >>> await client.list_inventory_related_resources(certificate_identifier='3f8a2c1d9b7e6f504a3c2b1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e91', next_token='AAEXAMPLENextTokenRelated11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_inventory_related_resources_input.ListInventoryRelatedResourcesInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_inventory_related_resources_output.ListInventoryRelatedResourcesOutput"
        ]:
            import capo_acm._operations.certificate_manager.list_inventory_related_resources

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_inventory_related_resources.async_list_inventory_related_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListInventoryRelatedResources")
        )
        input_: capo_acm.types.list_inventory_related_resources_input.ListInventoryRelatedResourcesInput = {
            "certificate_identifier": certificate_identifier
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

    async def iter_list_inventory_related_resources(
        self,
        *,
        certificate_identifier: "capo_acm.types.content_hash_identifier.ContentHashIdentifier",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_acm.types.inventory_related_resource.InventoryRelatedResource]":
        _token = next_token
        while True:
            _response = await self.list_inventory_related_resources(
                config_overrides=config_overrides,
                certificate_identifier=certificate_identifier,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("related_resources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_inventory_usages(
        self,
        *,
        certificate_identifier: "capo_acm.types.content_hash_identifier.ContentHashIdentifier",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_acm.types.list_inventory_usages_output.ListInventoryUsagesOutput":
        """Lists the places where one certificate was observed in use, such as load balancers and Amazon CloudFront distributions. Returns one page of usages and the total number of usages. Usages are sorted by target, in ascending order. To read the next page, repeat the request with the NextToken from the previous response and the same CertificateIdentifier. A NextToken from a request for a different certificate returns ValidationException. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. The operation returns ResourceNotFoundException before the first PutInventoryConfiguration call. Until then, only the management account can call it; a delegated administrator receives AccessDeniedException. It also returns ResourceNotFoundException when the inventory has no certificate with the identifier.

        Args:
            certificate_identifier (str): The identifier of the certificate whose usages to list, as SearchInventory returns it.
            max_results (int, optional): The maximum number of usages to return, 1 to 100. Defaults to 25.
            next_token (str, optional): The NextToken from the previous response, to read the next page.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List where a certificate is used
            The certificate is attached to an Application Load Balancer and an Amazon CloudFront distribution.

            >>> await client.list_inventory_usages(certificate_identifier='3f8a2c1d9b7e6f504a3c2b1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e91', max_results=25)
            List the usages of a certificate the inventory has not observed
            No certificate in the organization's inventory has this identifier.

            >>> await client.list_inventory_usages(certificate_identifier='9c1e4b7a2d5f8036e9b2c5f8a1d4e7b0c3f6a9d2e5b8c1f4a7d0e3b6c9f2a5d8')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_inventory_usages_input.ListInventoryUsagesInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_inventory_usages_output.ListInventoryUsagesOutput"
        ]:
            import capo_acm._operations.certificate_manager.list_inventory_usages

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_inventory_usages.async_list_inventory_usages(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListInventoryUsages")
        )
        input_: capo_acm.types.list_inventory_usages_input.ListInventoryUsagesInput = {
            "certificate_identifier": certificate_identifier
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

    async def iter_list_inventory_usages(
        self,
        *,
        certificate_identifier: "capo_acm.types.content_hash_identifier.ContentHashIdentifier",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_acm.types.inventory_usage.InventoryUsage]":
        _token = next_token
        while True:
            _response = await self.list_inventory_usages(
                config_overrides=config_overrides,
                certificate_identifier=certificate_identifier,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("usages",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.list_tags_for_certificate_response.ListTagsForCertificateResponse":
        """<p>Lists the tags that have been applied to the ACM certificate. Use the certificate's Amazon Resource Name (ARN) to specify the certificate. To add a tag to an ACM certificate, use the <a>AddTagsToCertificate</a> action. To delete a tag, use the <a>RemoveTagsFromCertificate</a> action. </p> <note> <p>This action applies only to the <code>certificate</code> resource type. For all other ACM resource types, use <a>ListTagsForResource</a> instead.</p> </note>

        Args:
            certificate_arn (str): <p>String that contains the ARN of the ACM certificate for which you want to list the tags. This must have the following form:</p> <p> <code>arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012</code> </p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a>.</p>

        Raises:
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_tags_for_certificate_request.ListTagsForCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_tags_for_certificate_response.ListTagsForCertificateResponse"
        ]:
            import capo_acm._operations.certificate_manager.list_tags_for_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_tags_for_certificate.async_list_tags_for_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForCertificate")
        )
        input_: capo_acm.types.list_tags_for_certificate_request.ListTagsForCertificateRequest = {
            "certificate_arn": certificate_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_acm.types.arn.Arn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists the tags associated with an ACM resource.</p> <note> <p>Use this action for all ACM resource types except the <code>certificate</code> resource type. For certificate resources, use <a>ListTagsForCertificate</a> instead.</p> </note> <p>To add one or more tags, use the <a>TagResource</a> action. To remove one or more tags, use the <a>UntagResource</a> action.</p>

        Args:
            resource_arn (str): <p>The ARN of the ACM resource for which to list tags.</p>

        Raises:
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_acm._operations.certificate_manager.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_acm.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_account_configuration(
        self,
        *,
        idempotency_token: "capo_acm.types.idempotency_token.IdempotencyToken",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        expiry_events: Optional[
            "capo_acm.types.expiry_events_configuration.ExpiryEventsConfiguration"
        ] = None,
    ) -> None:
        """<p>Adds or modifies account-level configurations in ACM. </p> <p>The supported configuration option is <code>DaysBeforeExpiry</code>. This option specifies the number of days prior to certificate expiration when ACM starts generating <code>EventBridge</code> events. ACM sends one event per day per certificate until the certificate expires. By default, accounts receive events starting 45 days before certificate expiration.</p>

        Args:
            expiry_events (capo_acm.types.expiry_events_configuration.ExpiryEventsConfiguration, optional): <p>Specifies expiration events associated with an account.</p>
            idempotency_token (str): <p>Customer-chosen string used to distinguish between calls to <code>PutAccountConfiguration</code>. Idempotency tokens time out after one hour. If you call <code>PutAccountConfiguration</code> multiple times with the same unexpired idempotency token, ACM treats it as the same request and returns the original result. If you change the idempotency token for each call, ACM treats each call as a new request.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.put_account_configuration_request.PutAccountConfigurationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.put_account_configuration

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.put_account_configuration.async_put_account_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutAccountConfiguration")
        )
        input_: capo_acm.types.put_account_configuration_request.PutAccountConfigurationRequest = {
            "idempotency_token": idempotency_token
        }
        if expiry_events is not None:
            input_["expiry_events"] = expiry_events

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_inventory_configuration(
        self,
        *,
        regional_scope: "capo_acm.types.regional_scope.RegionalScope",
        account_scope: "capo_acm.types.account_scope.AccountScope",
        status: "capo_acm.types.inventory_status.InventoryStatus",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        data_retention_days: Optional[int] = None,
        lifecycle_management: Optional[
            "capo_acm.types.lifecycle_management.LifecycleManagement"
        ] = None,
        expiry_notification: Optional[
            "capo_acm.types.inventory_expiry_notification.InventoryExpiryNotification"
        ] = None,
        inventory_tier: Optional["capo_acm.types.inventory_tier.InventoryTier"] = None,
    ) -> "capo_acm.types.put_inventory_configuration_output.PutInventoryConfigurationOutput":
        """Sets the organization's configuration for Certificate inventory for organizations, and returns it. The certificate inventory is the set of certificates observed in the organization's accounts. The first call with Status ENABLED creates the configuration. The Region of that call becomes the home Region, and later calls must be made there. Setup in the organization's accounts continues after the call returns. To follow it, read ProvisioningStatus with GetInventoryConfiguration. The caller must be the organization's management account or its delegated administrator in AWS Organizations. Otherwise, the operation returns AccessDeniedException. The first call starts the organization's AWS Certificate Manager (ACM) plan (Essentials or Pro), so only the management account can make it. A delegated administrator can make later calls as soon as it is registered. The call does not require that AWS Organizations trusted access is on, that all features are enabled in the organization, or that a delegated administrator is registered. Setup requires them. If a requirement is not met, GetInventoryConfiguration shows ProvisioningStatus FAILED, with a reason code and a message. The operation returns ConflictException for these calls: - A first call with Status DISABLED. - A call from a Region other than the home Region. - A call while a previous change is still being set up, unless it repeats the stored configuration. DataRetentionDays is not kept when you omit it. A call without it sets retention to 90 days, even if a different value is stored. LifecycleManagement turns Certificate actions for organizations on or off. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts. Omit LifecycleManagement to keep the stored value. The first call can turn certificate actions on, and no registered delegated administrator is needed. Status DISABLED also turns certificate actions off. Turning them on while Status is DISABLED returns ValidationException. To follow setup in the member accounts, read LifecycleManagement.ProvisioningStatus with GetInventoryConfiguration. ExpiryNotification sets certificate expiry notifications. Omit it to keep the stored setting, or set Enabled to false to turn notifications off. With Enabled true, Channel and TopicArn are required. The topic must be a standard (non-FIFO) Amazon SNS topic in the management account and the home Region. It must also be in the partition of the endpoint you call. Otherwise, the operation returns ValidationException. Each save with Enabled true verifies the topic again after the call returns. To follow it, read LastDeliveryStatus with GetInventoryConfiguration. A call that repeats the stored configuration returns it, even while a previous change is still being set up. To retry a failed setup, repeat the call with Status ENABLED after ProvisioningStatus is FAILED. With ExpiryNotification Enabled true, a repeated call also verifies the topic again. InventoryTier names the organization's ACM plan: Essentials or Pro. It is optional. Omit it to keep the current plan. While the organization has no plan, such as on the first call, a call with Status ENABLED must name one. Otherwise, it returns ValidationException. With Status ENABLED, the named plan is the plan to subscribe to. The first plan and a higher plan take effect immediately. A lower plan takes effect at the end of the billing period. With Status DISABLED, InventoryTier is ignored. Certificate actions turn off immediately. The plan ends at the end of the billing period, and collection stays on until then. Repeating the DISABLED call before then does not change the plan again. If the organization has no plan, a DISABLED call turns collection off immediately. Until the plan ends, a Status ENABLED call that omits InventoryTier leaves the end in place. To read the scheduled end, use InventoryTierConfiguration.ScheduledChange in GetInventoryConfiguration. A call that names the ending plan returns ConflictException. A call that names the other plan replaces the scheduled end with that plan. A scheduled downgrade cannot be taken back either. While one is scheduled, a call that names the plan in effect returns ConflictException. Only the management account can start, change, or end the plan. A delegated administrator call that would do so returns AccessDeniedException. A delegated administrator call succeeds when it omits InventoryTier or names the plan last requested. While the plan is scheduled to end, there is no requested plan, so a delegated administrator call that names any plan returns AccessDeniedException. The response does not include the plan. Read InventoryTierConfiguration with GetInventoryConfiguration, which can take a few seconds to show a change.

        Args:
            regional_scope (capo_acm.types.regional_scope.RegionalScope): The Regions to collect from.
            account_scope (capo_acm.types.account_scope.AccountScope): The accounts to collect from.
            data_retention_days (int, optional): How many days inventory data is kept, 90 to 365. When omitted, retention is set to 90 days, even if a different value is stored.
            status (capo_acm.types.inventory_status.InventoryStatus): ENABLED turns collection on. DISABLED turns collection off and keeps an existing configuration. If the organization has an ACM plan, DISABLED instead ends the plan at the end of the billing period. Collection stays on until then, and the configuration's Status stays ENABLED. To see when the plan ends, read InventoryTierConfiguration.ScheduledChange with GetInventoryConfiguration. Certificate actions for organizations still turn off immediately. Without a plan, DISABLED turns collection off immediately. DISABLED cannot create the organization's first configuration.
            lifecycle_management (capo_acm.types.lifecycle_management.LifecycleManagement, optional): Turns Certificate actions for organizations on or off. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate. Omit it to keep the stored value.
            expiry_notification (capo_acm.types.inventory_expiry_notification.InventoryExpiryNotification, optional): Certificate expiry notifications. Omit it to keep the stored setting. Set Enabled to false to turn notifications off. Members you leave out of ExpiryNotification take their defaults.
            inventory_tier (capo_acm.types.inventory_tier.InventoryTier, optional): The organization's ACM plan: Essentials or Pro. This API calls the ACM plan the inventory tier. Omit it to keep the current plan. With Status ENABLED, this is the plan to subscribe to. While the organization has no plan, such as on the first call, a call with Status ENABLED must name one. Otherwise, it returns ValidationException. With Status DISABLED, it is ignored, and the plan ends at the end of the billing period. Only the organization's management account can start, change, or end the plan. A delegated administrator call that would do so returns AccessDeniedException, even when its IAM policy allows the action. PutInventoryConfiguration never returns the plan. A template or script that always sends the same plan undoes a plan set another way. For example, it changes an upgrade made in the console back to the plan it sends. To leave the plan as it is, omit InventoryTier.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Collect from two Regions and every account
            DataRetentionDays is omitted, so data is kept for 90 days. Setup is still running when the call returns.

            >>> await client.put_inventory_configuration(regional_scope={'Mode': 'INCLUDE', 'Regions': ['us-east-1', 'eu-west-1']}, account_scope={'Mode': 'ALL_ACCOUNTS'}, status='ENABLED', inventory_tier='ESSENTIALS')
            Turn on collection and certificate actions
            The organization's first call. Setup in the member accounts is still running when the call returns.

            >>> await client.put_inventory_configuration(regional_scope={'Mode': 'ALL_REGIONS'}, account_scope={'Mode': 'ALL_ACCOUNTS'}, status='ENABLED', inventory_tier='PRO', lifecycle_management={'Status': 'ENABLED'})
            Turn on expiry notifications
            Notifications go daily to an Amazon SNS topic in the management account and home Region. They start 30 days before a certificate expires. The topic is verified after the call returns.

            >>> await client.put_inventory_configuration(regional_scope={'Mode': 'ALL_REGIONS'}, account_scope={'Mode': 'ALL_ACCOUNTS'}, status='ENABLED', inventory_tier='ESSENTIALS', expiry_notification={'Enabled': True, 'Channel': 'SNS', 'TopicArn': 'arn:aws:sns:us-east-1:111122223333:cert-expiry', 'LeadTimeDays': 30, 'Frequency': 'DAILY'})
            Put the configuration from another Region
            The configuration's home Region is us-east-1, and this call was made in eu-west-1.

            >>> await client.put_inventory_configuration(regional_scope={'Mode': 'ALL_REGIONS'}, account_scope={'Mode': 'ALL_ACCOUNTS'}, status='ENABLED')
            Turn off collection and end the ACM plan
            The organization is on the Pro plan. The plan ends at the end of the billing period, and collection stays on until then. GetInventoryConfiguration reports the scheduled end.

            >>> await client.put_inventory_configuration(regional_scope={'Mode': 'ALL_REGIONS'}, account_scope={'Mode': 'ALL_ACCOUNTS'}, status='DISABLED')
            Change the Regions from the delegated administrator
            The delegated administrator narrows collection to two Regions. InventoryTier is omitted, so the organization's ACM plan is unchanged.

            >>> await client.put_inventory_configuration(regional_scope={'Mode': 'INCLUDE', 'Regions': ['us-east-1', 'eu-west-1']}, account_scope={'Mode': 'ALL_ACCOUNTS'}, status='ENABLED')
            Turn on collection without an ACM plan
            The organization's first call omits InventoryTier. The message calls the ACM plan a tier.

            >>> await client.put_inventory_configuration(regional_scope={'Mode': 'ALL_REGIONS'}, account_scope={'Mode': 'ALL_ACCOUNTS'}, status='ENABLED')
            Change the ACM plan from the delegated administrator
            The organization is on the Essentials plan, and the delegated administrator asks for Pro. Only the management account can change the plan. The message calls the ACM plan a tier.

            >>> await client.put_inventory_configuration(regional_scope={'Mode': 'ALL_REGIONS'}, account_scope={'Mode': 'ALL_ACCOUNTS'}, status='ENABLED', inventory_tier='PRO')
            Turn collection back on before the ACM plan ends
            The Pro plan is scheduled to end on December 1, 2026, and the call asks for Pro again before then. The message calls the ACM plan a tier.

            >>> await client.put_inventory_configuration(regional_scope={'Mode': 'ALL_REGIONS'}, account_scope={'Mode': 'ALL_ACCOUNTS'}, status='ENABLED', inventory_tier='PRO')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.put_inventory_configuration_input.PutInventoryConfigurationInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.put_inventory_configuration_output.PutInventoryConfigurationOutput"
        ]:
            import capo_acm._operations.certificate_manager.put_inventory_configuration

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.put_inventory_configuration.async_put_inventory_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutInventoryConfiguration")
        )
        input_: capo_acm.types.put_inventory_configuration_input.PutInventoryConfigurationInput = {
            "regional_scope": regional_scope,
            "account_scope": account_scope,
            "status": status,
        }
        if data_retention_days is not None:
            input_["data_retention_days"] = data_retention_days
        if lifecycle_management is not None:
            input_["lifecycle_management"] = lifecycle_management
        if expiry_notification is not None:
            input_["expiry_notification"] = expiry_notification
        if inventory_tier is not None:
            input_["inventory_tier"] = inventory_tier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def remove_tags_from_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        tags: "capo_acm.types.tag_list.TagList",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Remove one or more tags from an ACM certificate. A tag consists of a key-value pair. If you do not specify the value portion of the tag when calling this function, the tag will be removed regardless of value. If you specify a value, the tag is removed only if it is associated with the specified value. </p> <note> <p>This action applies only to the <code>certificate</code> resource type. For all other ACM resource types, use <a>UntagResource</a> instead.</p> </note> <p>To add tags to a certificate, use the <a>AddTagsToCertificate</a> action. To view all of the tags that have been applied to a specific ACM certificate, use the <a>ListTagsForCertificate</a> action. </p>

        Args:
            certificate_arn (str): <p>String that contains the ARN of the ACM Certificate with one or more tags that you want to remove. This must be of the form:</p> <p> <code>arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012</code> </p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a>.</p>
            tags (list[capo_acm.types.tag.Tag]): <p>The key-value pair that defines the tag to remove.</p>

        Raises:
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter was invalid.</p>
            capo_acm.errors.invalid_tag_exception.InvalidTagException: <p>One or both of the values that make up the key-value pair is not valid. For example, you cannot specify a tag value that begins with <code>aws:</code>.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.tag_policy_exception.TagPolicyException: <p>A specified tag did not comply with an existing tag policy and was rejected.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.remove_tags_from_certificate_request.RemoveTagsFromCertificateRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.remove_tags_from_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.remove_tags_from_certificate.async_remove_tags_from_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RemoveTagsFromCertificate")
        )
        input_: capo_acm.types.remove_tags_from_certificate_request.RemoveTagsFromCertificateRequest = {
            "certificate_arn": certificate_arn,
            "tags": tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def renew_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Renews an <a href="https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html">eligible ACM certificate</a>. In order to renew your Amazon Web Services Private CA certificates with ACM, you must first <a href="https://docs.aws.amazon.com/privateca/latest/userguide/assign-permissions.html#PcaPermissions">grant the ACM service principal permission to do so</a>. For more information, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html">Testing Managed Renewal</a> in the ACM User Guide.</p>

        Args:
            certificate_arn (str): <p>String that contains the ARN of the ACM certificate to be renewed. This must be of the form:</p> <p> <code>arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012</code> </p> <p>For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a>.</p>

        Raises:
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.request_in_progress_exception.RequestInProgressException: <p>The certificate request is in process and the certificate in your account has not yet been issued.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.renew_certificate_request.RenewCertificateRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.renew_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.renew_certificate.async_renew_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RenewCertificate")
        )
        input_: capo_acm.types.renew_certificate_request.RenewCertificateRequest = {
            "certificate_arn": certificate_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def renew_member_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.member_certificate_arn.MemberCertificateArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.renew_member_certificate_output.RenewMemberCertificateOutput":
        """Renews an AWS Certificate Manager (ACM) certificate in a member account of the caller's organization. ACM applies the rules of its RenewCertificate operation, including which certificates it can renew. For details, see RenewCertificate in the AWS Certificate Manager API Reference. The caller must be the organization's management account or its delegated administrator. The operation acts in the member account and Region that the certificate ARN names. It returns AccessDeniedException in these cases, and, except where noted, the message names the unmet condition: - The caller's account is not in an organization, or the organization is not active in AWS Certificate Manager. - The caller is neither the management account nor the delegated administrator. - The certificate is in the caller's own account. Call the ACM operation in that account instead. - The organization has no certificate inventory configuration. - Certificate actions for organizations are turned off. Certificate actions are the operations that act on certificates and certificate authorities in member accounts. Turn them on with LifecycleManagement in PutInventoryConfiguration. - The certificate's Region is outside the RegionalScope of the configuration. - The certificate's account is not an active member of the organization, or is outside the AccountScope of the configuration. - The Regions enabled for the certificate's account are not recorded yet. - AWS Certificate Manager is not authorized to act in the certificate's account, because the account is not in the organization or access setup there has not finished. If member operations are not available in the Region you call, the operation returns AccessDeniedException with the message Unauthorized, before any of the checks above. An ARN that is malformed, does not name an ACM certificate, is in another partition, or names an unknown Region also returns AccessDeniedException with the message Unauthorized. A call outside the organization's home Region returns ResourceNotFoundException, and the message names the home Region. A certificate ARN whose Region is not enabled for its account, or where ACM is not available, returns ValidationException. A certificate ARN that is too long for the operation to act on, even within the length limit of CertificateArn, also returns ValidationException. Errors that ACM returns in the member account are returned as these errors: - ResourceNotFoundException: ACM did not find the certificate. - ConflictException: ACM reports a conflict, such as a certificate state that does not allow the change. - ValidationException: ACM rejects the request, or reports that a quota is reached. - ThrottlingException: ACM throttles the call. Any other error returns InternalServerException.

        Args:
            certificate_arn (str): The ARN of the certificate to renew.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Renew a certificate in a member account
            The delegated administrator renews a certificate that account 444455556666 holds in us-west-2.

            >>> await client.renew_member_certificate(certificate_arn='arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222')
            Renew a certificate that does not exist
            ACM in the member account has no certificate with this ARN.

            >>> await client.renew_member_certificate(certificate_arn='arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.renew_member_certificate_input.RenewMemberCertificateInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.renew_member_certificate_output.RenewMemberCertificateOutput"
        ]:
            import capo_acm._operations.certificate_manager.renew_member_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.renew_member_certificate.async_renew_member_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RenewMemberCertificate")
        )
        input_: capo_acm.types.renew_member_certificate_input.RenewMemberCertificateInput = {
            "certificate_arn": certificate_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def request_certificate(
        self,
        *,
        domain_name: "capo_acm.types.domain_name_string.DomainNameString",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        validation_method: Optional[
            "capo_acm.types.validation_method.ValidationMethod"
        ] = None,
        subject_alternative_names: Optional[
            "capo_acm.types.domain_list.DomainList"
        ] = None,
        idempotency_token: Optional[
            "capo_acm.types.idempotency_token.IdempotencyToken"
        ] = None,
        domain_validation_options: Optional[
            "capo_acm.types.domain_validation_option_list.DomainValidationOptionList"
        ] = None,
        options: Optional[
            "capo_acm.types.certificate_options.CertificateOptions"
        ] = None,
        certificate_authority_arn: Optional["capo_acm.types.pca_arn.PcaArn"] = None,
        tags: Optional["capo_acm.types.tag_list.TagList"] = None,
        key_algorithm: Optional["capo_acm.types.key_algorithm.KeyAlgorithm"] = None,
        managed_by: Optional[
            "capo_acm.types.certificate_managed_by.CertificateManagedBy"
        ] = None,
        certificate_usage: Optional[
            "capo_acm.types.certificate_usage.CertificateUsage"
        ] = None,
        root_hierarchy_type: Optional[
            "capo_acm.types.root_hierarchy_type.RootHierarchyType"
        ] = None,
    ) -> "capo_acm.types.request_certificate_response.RequestCertificateResponse":
        """<p>Requests an ACM certificate for use with other Amazon Web Services services. To request an ACM certificate, you must specify a fully qualified domain name (FQDN) in the <code>DomainName</code> parameter. You can also specify additional FQDNs in the <code>SubjectAlternativeNames</code> parameter. </p> <p>If you are requesting a private certificate, domain validation is not required. If you are requesting a public certificate, each domain name that you specify must be validated to verify that you own or control the domain. You can use <a href="https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate-dns.html">DNS validation</a> or <a href="https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate-email.html">email validation</a>. We recommend that you use DNS validation.</p> <note> <p>ACM behavior differs from the <a href="https://datatracker.ietf.org/doc/html/rfc6125#appendix-B.2">RFC 6125</a> specification of the certificate validation process. ACM first checks for a Subject Alternative Name, and, if it finds one, ignores the common name (CN).</p> </note> <p>After successful completion of the <code>RequestCertificate</code> action, there is a delay of several seconds before you can retrieve information about the new certificate.</p>

        Args:
            domain_name (str): <p>Fully qualified domain name (FQDN), such as www.example.com, that you want to secure with an ACM certificate. Use an asterisk (*) to create a wildcard certificate that protects several sites in the same domain. For example, *.example.com protects www.example.com, site.example.com, and images.example.com. </p> <p>In compliance with <a href="https://datatracker.ietf.org/doc/html/rfc5280">RFC 5280</a>, the length of the domain name (technically, the Common Name) that you provide cannot exceed 64 octets (characters), including periods. To add a longer domain name, specify it in the Subject Alternative Name field, which supports names up to 253 octets in length. </p>
            validation_method (capo_acm.types.validation_method.ValidationMethod, optional): <p>The method you want to use if you are requesting a public certificate to validate that you own or control domain. You can <a href="https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate-dns.html">validate with DNS</a> or <a href="https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate-email.html">validate with email</a>. We recommend that you use DNS validation. </p>
            subject_alternative_names (list[str], optional): <p>Additional FQDNs to be included in the Subject Alternative Name extension of the ACM certificate. For example, add the name www.example.net to a certificate for which the <code>DomainName</code> field is www.example.com if users can reach your site by using either name. The maximum number of domain names that you can add to an ACM certificate is 100. However, the initial quota is 10 domain names. If you need more than 10 names, you must request a quota increase. For more information, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-limits.html">Quotas</a>.</p> <p> The maximum length of a SAN DNS name is 253 octets. The name is made up of multiple labels separated by periods. No label can be longer than 63 octets. Consider the following examples: </p> <ul> <li> <p> <code>(63 octets).(63 octets).(63 octets).(61 octets)</code> is legal because the total length is 253 octets (63+1+63+1+63+1+61) and no label exceeds 63 octets.</p> </li> <li> <p> <code>(64 octets).(63 octets).(63 octets).(61 octets)</code> is not legal because the total length exceeds 253 octets (64+1+63+1+63+1+61) and the first label exceeds 63 octets.</p> </li> <li> <p> <code>(63 octets).(63 octets).(63 octets).(62 octets)</code> is not legal because the total length of the DNS name (63+1+63+1+63+1+62) exceeds 253 octets.</p> </li> </ul>
            idempotency_token (str, optional): <p>Customer chosen string that can be used to distinguish between calls to <code>RequestCertificate</code>. Idempotency tokens time out after one hour. Therefore, if you call <code>RequestCertificate</code> multiple times with the same idempotency token within one hour, ACM recognizes that you are requesting only one certificate and will issue only one. If you change the idempotency token for each call, ACM recognizes that you are requesting multiple certificates.</p>
            domain_validation_options (list[capo_acm.types.domain_validation_option.DomainValidationOption], optional): <p>The domain name that you want ACM to use to send you emails so that you can validate domain ownership.</p>
            options (capo_acm.types.certificate_options.CertificateOptions, optional): <p>You can use this parameter to specify whether to export your certificate.</p> <p>Certificate transparency logging opt-out is no longer available. ACM records all public certificates other than Amazon N2 certificates in a certificate transparency log. For more information, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-concepts.html#concept-transparency">Certificate Transparency Logging</a>.</p> <p>You can export public ACM certificates to use with Amazon Web Services services as well as outside the Amazon Web Services Cloud. For more information, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-exportable-certificates.html">Certificate Manager exportable public certificate</a>.</p>
            certificate_authority_arn (str, optional): <p>The Amazon Resource Name (ARN) of the private certificate authority (CA) that will be used to issue the certificate. If you do not provide an ARN and you are trying to request a private certificate, ACM will attempt to issue a public certificate. For more information about private CAs, see the <a href="https://docs.aws.amazon.com/privateca/latest/userguide/PcaWelcome.html">Amazon Web Services Private Certificate Authority</a> user guide. The ARN must have the following form: </p> <p> <code>arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012</code> </p>
            tags (list[capo_acm.types.tag.Tag], optional): <p>One or more resource tags to associate with the certificate.</p>
            key_algorithm (capo_acm.types.key_algorithm.KeyAlgorithm, optional): <p>Specifies the algorithm of the public and private key pair that your certificate uses to encrypt data. RSA is the default key algorithm for ACM certificates. Elliptic Curve Digital Signature Algorithm (ECDSA) keys are smaller, offering security comparable to RSA keys but with greater computing efficiency. However, ECDSA is not supported by all network clients. Some Amazon Web Services services may require RSA keys, or only support ECDSA keys of a particular size, while others allow the use of either RSA and ECDSA keys to ensure that compatibility is not broken. Check the requirements for the Amazon Web Services service where you plan to deploy your certificate. For more information about selecting an algorithm, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate-characteristics.html#algorithms-term">Key algorithms</a>.</p> <note> <p>Algorithms supported for an ACM certificate request include: </p> <ul> <li> <p> <code>RSA_2048</code> </p> </li> <li> <p> <code>EC_prime256v1</code> </p> </li> <li> <p> <code>EC_secp384r1</code> </p> </li> </ul> <p>Other listed algorithms are for imported certificates only. </p> </note> <note> <p>When you request a private PKI certificate signed by a CA from Amazon Web Services Private CA, the specified signing algorithm family (RSA or ECDSA) must match the algorithm family of the CA's secret key.</p> </note> <p>Default: RSA_2048</p>
            managed_by (capo_acm.types.certificate_managed_by.CertificateManagedBy, optional): <p>Identifies the Amazon Web Services service that manages the certificate issued by ACM.</p>
            certificate_usage (capo_acm.types.certificate_usage.CertificateUsage, optional): <p>The Extended Key Usage profile of the certificate. You can specify this parameter only when <code>RootHierarchyType</code> is <code>N2_AMAZON_MANAGED</code> or <code>N2_SFG2_AMAZON_MANAGED</code>. If you specify <code>CertificateUsage</code> with any other root hierarchy type, or without <code>RootHierarchyType</code>, the request fails with a <code>ValidationException</code>.</p> <ul> <li> <p> <code>CLIENT_AND_SERVER_AUTH</code> authenticates both the client and the server. Valid for both N2 root hierarchy types.</p> </li> <li> <p> <code>CLIENT_AUTH_ONLY</code> authenticates only the client. Valid only for <code>N2_AMAZON_MANAGED</code>.</p> </li> </ul> <p>Default: CLIENT_AND_SERVER_AUTH</p>
            root_hierarchy_type (capo_acm.types.root_hierarchy_type.RootHierarchyType, optional): <p>The root hierarchy from which ACM issues the certificate. Specify one of the following values to request an Amazon N2 certificate:</p> <ul> <li> <p> <code>N2_AMAZON_MANAGED</code> – An Amazon N2 certificate that chains to an Amazon N2 root. The maximum validity period, which is also the default, is 395 days.</p> </li> <li> <p> <code>N2_SFG2_AMAZON_MANAGED</code> – An Amazon N2 certificate that chains to an Amazon N2 root cross-signed by Starfield G2. The maximum validity period, which is also the default, is 98 days.</p> </li> </ul> <p>You cannot specify <code>RootHierarchyType</code> together with <code>CertificateAuthorityArn</code>.</p> <p>If you omit this parameter, ACM issues a standard public certificate. A request that specifies any value other than <code>N2_AMAZON_MANAGED</code> or <code>N2_SFG2_AMAZON_MANAGED</code> fails with a <code>ValidationException</code>.</p> <p>An Amazon N2 certificate request must specify a <code>ValidationMethod</code> of <code>DNS</code>. Amazon N2 certificates are not recorded in a certificate transparency log.</p> <p>A request for a validity period longer than the maximum fails with a <code>ValidationException</code>.</p> <note> <p>Algorithms supported for an N2 certificate request include: </p> <ul> <li> <p> <code>RSA_2048</code> </p> </li> <li> <p> <code>EC_prime256v1</code> </p> </li> <li> <p> <code>EC_secp384r1</code> </p> </li> </ul> </note>

        Raises:
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.invalid_domain_validation_options_exception.InvalidDomainValidationOptionsException: <p>One or more values in the <a>DomainValidationOption</a> structure is incorrect.</p>
            capo_acm.errors.invalid_parameter_exception.InvalidParameterException: <p>An input parameter was invalid.</p>
            capo_acm.errors.invalid_tag_exception.InvalidTagException: <p>One or both of the values that make up the key-value pair is not valid. For example, you cannot specify a tag value that begins with <code>aws:</code>.</p>
            capo_acm.errors.limit_exceeded_exception.LimitExceededException: <p>An ACM quota has been exceeded.</p>
            capo_acm.errors.tag_policy_exception.TagPolicyException: <p>A specified tag did not comply with an existing tag policy and was rejected.</p>
            capo_acm.errors.too_many_tags_exception.TooManyTagsException: <p>The request contains too many tags. Try the request again with fewer tags.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.request_certificate_request.RequestCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.request_certificate_response.RequestCertificateResponse"
        ]:
            import capo_acm._operations.certificate_manager.request_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.request_certificate.async_request_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RequestCertificate")
        )
        input_: capo_acm.types.request_certificate_request.RequestCertificateRequest = {
            "domain_name": domain_name
        }
        if validation_method is not None:
            input_["validation_method"] = validation_method
        if subject_alternative_names is not None:
            input_["subject_alternative_names"] = subject_alternative_names
        if idempotency_token is not None:
            input_["idempotency_token"] = idempotency_token
        if domain_validation_options is not None:
            input_["domain_validation_options"] = domain_validation_options
        if options is not None:
            input_["options"] = options
        if certificate_authority_arn is not None:
            input_["certificate_authority_arn"] = certificate_authority_arn
        if tags is not None:
            input_["tags"] = tags
        if key_algorithm is not None:
            input_["key_algorithm"] = key_algorithm
        if managed_by is not None:
            input_["managed_by"] = managed_by
        if certificate_usage is not None:
            input_["certificate_usage"] = certificate_usage
        if root_hierarchy_type is not None:
            input_["root_hierarchy_type"] = root_hierarchy_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def resend_validation_email(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        domain: "capo_acm.types.domain_name_string.DomainNameString",
        validation_domain: "capo_acm.types.domain_name_string.DomainNameString",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Resends the email that requests domain ownership validation. The domain owner or an authorized representative must approve the ACM certificate before it can be issued. The certificate can be approved by clicking a link in the mail to navigate to the Amazon certificate approval website and then clicking <b>I Approve</b>. However, the validation email can be blocked by spam filters. Therefore, if you do not receive the original mail, you can request that the mail be resent within 72 hours of requesting the ACM certificate. If more than 72 hours have elapsed since your original request or since your last attempt to resend validation mail, you must request a new certificate. For more information about setting up your contact email addresses, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/setup-email.html">Configure Email for your Domain</a>. </p>

        Args:
            certificate_arn (str): <p>String that contains the ARN of the requested certificate. The certificate ARN is generated and returned by the <a>RequestCertificate</a> action as soon as the request is made. By default, using this parameter causes email to be sent to all top-level domains you specified in the certificate request. The ARN must be of the form: </p> <p> <code>arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012</code> </p>
            domain (str): <p>The fully qualified domain name (FQDN) of the certificate that needs to be validated.</p>
            validation_domain (str): <p>The base validation domain that will act as the suffix of the email addresses that are used to send the emails. This must be the same as the <code>Domain</code> value or a superdomain of the <code>Domain</code> value. For example, if you requested a certificate for <code>site.subdomain.example.com</code> and specify a <b>ValidationDomain</b> of <code>subdomain.example.com</code>, ACM sends email to the the following five addresses:</p> <ul> <li> <p>admin@subdomain.example.com</p> </li> <li> <p>administrator@subdomain.example.com</p> </li> <li> <p>hostmaster@subdomain.example.com</p> </li> <li> <p>postmaster@subdomain.example.com</p> </li> <li> <p>webmaster@subdomain.example.com</p> </li> </ul>

        Raises:
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.invalid_domain_validation_options_exception.InvalidDomainValidationOptionsException: <p>One or more values in the <a>DomainValidationOption</a> structure is incorrect.</p>
            capo_acm.errors.invalid_state_exception.InvalidStateException: <p>Processing has reached an invalid state.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.resend_validation_email_request.ResendValidationEmailRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.resend_validation_email

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.resend_validation_email.async_resend_validation_email(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ResendValidationEmail")
        )
        input_: capo_acm.types.resend_validation_email_request.ResendValidationEmailRequest = {
            "certificate_arn": certificate_arn,
            "domain": domain,
            "validation_domain": validation_domain,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def restore_member_certificate_authority(
        self,
        *,
        certificate_authority_arn: "capo_acm.types.member_certificate_authority_arn.MemberCertificateAuthorityArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.restore_member_certificate_authority_output.RestoreMemberCertificateAuthorityOutput":
        """Restores a deleted private certificate authority (CA) in a member account of the caller's organization. AWS Private Certificate Authority (AWS Private CA) applies the rules of its RestoreCertificateAuthority operation, including which CAs can be restored and until when. For details, see RestoreCertificateAuthority in the AWS Private CA API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see UpdateMemberCertificateAuthority.

        Args:
            certificate_authority_arn (str): The ARN of the certificate authority to restore.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Restore a deleted certificate authority in a member account
            The certificate authority in account 444455556666 was deleted and is still in its permanent deletion period.

            >>> await client.restore_member_certificate_authority(certificate_authority_arn='arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012')
            Restore a certificate authority that is not deleted
            AWS Private CA rejects the request because the certificate authority is not deleted.

            >>> await client.restore_member_certificate_authority(certificate_authority_arn='arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.restore_member_certificate_authority_input.RestoreMemberCertificateAuthorityInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.restore_member_certificate_authority_output.RestoreMemberCertificateAuthorityOutput"
        ]:
            import capo_acm._operations.certificate_manager.restore_member_certificate_authority

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.restore_member_certificate_authority.async_restore_member_certificate_authority(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RestoreMemberCertificateAuthority")
        )
        input_: capo_acm.types.restore_member_certificate_authority_input.RestoreMemberCertificateAuthorityInput = {
            "certificate_authority_arn": certificate_authority_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_acme_account(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        account_url: str,
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Revokes an ACME account, preventing it from requesting or revoking certificates. This operation is irreversible.</p>

        Args:
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>
            account_url (str): <p>The URL of the ACME account to revoke.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.revoke_acme_account_request.RevokeAcmeAccountRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.revoke_acme_account

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.revoke_acme_account.async_revoke_acme_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeAcmeAccount")
        )
        input_: capo_acm.types.revoke_acme_account_request.RevokeAcmeAccountRequest = {
            "acme_endpoint_arn": acme_endpoint_arn,
            "account_url": account_url,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_acme_external_account_binding(
        self,
        *,
        acme_external_account_binding_arn: "capo_acm.types.acme_external_account_binding_arn.AcmeExternalAccountBindingArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Revokes an external account binding, preventing new ACME accounts from being registered using this binding. Existing ACME accounts that were previously registered using the binding are not affected and must be revoked separately.</p>

        Args:
            acme_external_account_binding_arn (str): <p>The Amazon Resource Name (ARN) of the ACME external account binding to revoke.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.revoke_acme_external_account_binding_request.RevokeAcmeExternalAccountBindingRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.revoke_acme_external_account_binding

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.revoke_acme_external_account_binding.async_revoke_acme_external_account_binding(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeAcmeExternalAccountBinding")
        )
        input_: capo_acm.types.revoke_acme_external_account_binding_request.RevokeAcmeExternalAccountBindingRequest = {
            "acme_external_account_binding_arn": acme_external_account_binding_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        revocation_reason: "capo_acm.types.revocation_reason.RevocationReason",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.revoke_certificate_response.RevokeCertificateResponse":
        """<p>Revokes a public ACM certificate. You can only revoke certificates that have been previously exported.</p> <important> <p>Once a certificate is revoked, you cannot reuse the certificate. Revoking a certificate is permanent.</p> </important>

        Args:
            certificate_arn (str): <p>The Amazon Resource Name (ARN) of the public or private certificate that will be revoked. The ARN must have the following form: </p> <p> <code>arn:aws:acm:region:account:certificate/12345678-1234-1234-1234-123456789012</code> </p>
            revocation_reason (capo_acm.types.revocation_reason.RevocationReason): <p>Specifies why you revoked the certificate.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.resource_in_use_exception.ResourceInUseException: <p>The certificate is in use by another Amazon Web Services service in the caller's account. Remove the association and try again.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.revoke_certificate_request.RevokeCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.revoke_certificate_response.RevokeCertificateResponse"
        ]:
            import capo_acm._operations.certificate_manager.revoke_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.revoke_certificate.async_revoke_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeCertificate")
        )
        input_: capo_acm.types.revoke_certificate_request.RevokeCertificateRequest = {
            "certificate_arn": certificate_arn,
            "revocation_reason": revocation_reason,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_member_certificate(
        self,
        *,
        certificate_arn: "capo_acm.types.member_certificate_arn.MemberCertificateArn",
        revocation_reason: "capo_acm.types.acm_revocation_reason.AcmRevocationReason",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> (
        "capo_acm.types.revoke_member_certificate_output.RevokeMemberCertificateOutput"
    ):
        """Revokes an AWS Certificate Manager (ACM) certificate in a member account of the caller's organization, and returns the ARN of the revoked certificate. ACM applies the rules of its RevokeCertificate operation, including which certificates it can revoke. For details, see RevokeCertificate in the AWS Certificate Manager API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see RenewMemberCertificate.

        Args:
            certificate_arn (str): The ARN of the certificate to revoke.
            revocation_reason (capo_acm.types.acm_revocation_reason.AcmRevocationReason): Why the certificate is revoked.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Revoke a certificate in a member account
            The certificate's private key was exposed.

            >>> await client.revoke_member_certificate(certificate_arn='arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222', revocation_reason='KEY_COMPROMISE')
            Revoke a certificate that is already revoked
            ACM in the member account has already revoked the certificate.

            >>> await client.revoke_member_certificate(certificate_arn='arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222', revocation_reason='SUPERSEDED')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.revoke_member_certificate_input.RevokeMemberCertificateInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.revoke_member_certificate_output.RevokeMemberCertificateOutput"
        ]:
            import capo_acm._operations.certificate_manager.revoke_member_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.revoke_member_certificate.async_revoke_member_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeMemberCertificate")
        )
        input_: capo_acm.types.revoke_member_certificate_input.RevokeMemberCertificateInput = {
            "certificate_arn": certificate_arn,
            "revocation_reason": revocation_reason,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_member_issued_certificate(
        self,
        *,
        certificate_authority_arn: "capo_acm.types.member_certificate_authority_arn.MemberCertificateAuthorityArn",
        certificate_serial: "capo_acm.types.certificate_serial_number.CertificateSerialNumber",
        revocation_reason: "capo_acm.types.private_ca_revocation_reason.PrivateCaRevocationReason",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.revoke_member_issued_certificate_output.RevokeMemberIssuedCertificateOutput":
        """Revokes a certificate that a private certificate authority (CA) in a member account of the caller's organization issued. AWS Private Certificate Authority (AWS Private CA) applies the rules of its RevokeCertificate operation, including which certificates it can revoke. For details, see RevokeCertificate in the AWS Private CA API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see UpdateMemberCertificateAuthority.

        Args:
            certificate_authority_arn (str): The ARN of the certificate authority that issued the certificate.
            certificate_serial (str): The serial number of the certificate to revoke.
            revocation_reason (capo_acm.types.private_ca_revocation_reason.PrivateCaRevocationReason): Why the certificate is revoked.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Revoke a certificate a member account's certificate authority issued
            The certificate authority in account 444455556666 issued a certificate whose private key was exposed.

            >>> await client.revoke_member_issued_certificate(certificate_authority_arn='arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012', certificate_serial='79:3f:0d:5b:6a:04:12:5e:2c:9c:fb:52:37:35:98:fe', revocation_reason='KEY_COMPROMISE')
            Revoke a certificate that is already revoked
            AWS Private CA in the member account has already revoked the certificate.

            >>> await client.revoke_member_issued_certificate(certificate_authority_arn='arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012', certificate_serial='79:3f:0d:5b:6a:04:12:5e:2c:9c:fb:52:37:35:98:fe', revocation_reason='SUPERSEDED')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.revoke_member_issued_certificate_input.RevokeMemberIssuedCertificateInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.revoke_member_issued_certificate_output.RevokeMemberIssuedCertificateOutput"
        ]:
            import capo_acm._operations.certificate_manager.revoke_member_issued_certificate

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.revoke_member_issued_certificate.async_revoke_member_issued_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeMemberIssuedCertificate")
        )
        input_: capo_acm.types.revoke_member_issued_certificate_input.RevokeMemberIssuedCertificateInput = {
            "certificate_authority_arn": certificate_authority_arn,
            "certificate_serial": certificate_serial,
            "revocation_reason": revocation_reason,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_certificates(
        self,
        *,
        config_overrides: Optional[AsyncACMClientConfig] = None,
        filter_statement: Optional[
            "capo_acm.types.certificate_filter_statement.CertificateFilterStatement"
        ] = None,
        max_results: Optional[
            "capo_acm.types.search_max_results.SearchMaxResults"
        ] = None,
        next_token: Optional["capo_acm.types.next_token.NextToken"] = None,
        sort_by: Optional[
            "capo_acm.types.search_certificates_sort_by.SearchCertificatesSortBy"
        ] = None,
        sort_order: Optional[
            "capo_acm.types.search_certificates_sort_order.SearchCertificatesSortOrder"
        ] = None,
    ) -> "capo_acm.types.search_certificates_response.SearchCertificatesResponse":
        """<p>Retrieves a list of certificates matching search criteria. You can filter certificates by X.509 attributes and ACM specific properties like certificate status, type and renewal eligibility. This operation provides more flexible filtering than <a>ListCertificates</a> by supporting complex filter statements.</p>

        Args:
            filter_statement (capo_acm.types.certificate_filter_statement.CertificateFilterStatement, optional): <p>A filter statement that defines the search criteria. You can combine multiple filters using AND, OR, and NOT logical operators to create complex queries.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. Default is 100.</p>
            next_token (str, optional): <p>Use this parameter only when paginating results and only in a subsequent request after you receive a response with truncated results. Set it to the value of <code>NextToken</code> from the response you just received.</p>
            sort_by (capo_acm.types.search_certificates_sort_by.SearchCertificatesSortBy, optional): <p>Specifies the field to sort results by. Valid values are CREATED_AT, NOT_AFTER, STATUS, RENEWAL_STATUS, EXPORTED, IN_USE, NOT_BEFORE, KEY_ALGORITHM, TYPE, CERTIFICATE_ARN, COMMON_NAME, REVOKED_AT, RENEWAL_ELIGIBILITY, ISSUED_AT, MANAGED_BY, EXPORT_OPTION, VALIDATION_METHOD, and IMPORTED_AT.</p>
            sort_order (capo_acm.types.search_certificates_sort_order.SearchCertificatesSortOrder, optional): <p>Specifies the order of sorted results. Valid values are ASCENDING or DESCENDING.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.search_certificates_request.SearchCertificatesRequest]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.search_certificates_response.SearchCertificatesResponse"
        ]:
            import capo_acm._operations.certificate_manager.search_certificates

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.search_certificates.async_search_certificates(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchCertificates")
        )
        input_: capo_acm.types.search_certificates_request.SearchCertificatesRequest = {}
        if filter_statement is not None:
            input_["filter_statement"] = filter_statement
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if sort_order is not None:
            input_["sort_order"] = sort_order

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_certificates(
        self,
        *,
        config_overrides: Optional[AsyncACMClientConfig] = None,
        filter_statement: Optional[
            "capo_acm.types.certificate_filter_statement.CertificateFilterStatement"
        ] = None,
        max_results: Optional[
            "capo_acm.types.search_max_results.SearchMaxResults"
        ] = None,
        next_token: Optional["capo_acm.types.next_token.NextToken"] = None,
        sort_by: Optional[
            "capo_acm.types.search_certificates_sort_by.SearchCertificatesSortBy"
        ] = None,
        sort_order: Optional[
            "capo_acm.types.search_certificates_sort_order.SearchCertificatesSortOrder"
        ] = None,
    ) -> "AsyncIterator[capo_acm.types.certificate_search_result.CertificateSearchResult]":
        _token = next_token
        while True:
            _response = await self.search_certificates(
                config_overrides=config_overrides,
                filter_statement=filter_statement,
                max_results=max_results,
                next_token=_token,
                sort_by=sort_by,
                sort_order=sort_order,
            )
            _page = _resolve_path(_response, ("results",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def search_inventory(
        self,
        *,
        config_overrides: Optional[AsyncACMClientConfig] = None,
        filter: Optional[
            "capo_acm.types.inventory_filter_statement.InventoryFilterStatement"
        ] = None,
        sort_by: Optional["capo_acm.types.sort_field.SortField"] = None,
        sort_order: Optional[
            "capo_acm.types.inventory_sort_order.InventorySortOrder"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_acm.types.search_inventory_output.SearchInventoryOutput":
        """Searches Certificate inventory for organizations and returns one page of certificates, with the number that match. The certificate inventory is the set of certificates observed in the organization's accounts. Filter combines typed predicates with And, Or, and Not. Omit it to search every certificate. These limits apply: - An And or Or list holds 1 to 15 statements. - Statements nest at most 3 levels deep. Filter itself is level 1, and each statement inside an And, Or, or Not is one level deeper. For example, an And of Not statements that each hold a predicate is 3 levels deep. - A filter holds at most 20 predicates in total. Results are sorted by NotAfter, latest first, unless SortBy and SortOrder say otherwise. To read the next page, repeat the request with the NextToken from the previous response. Keep the same Filter, SortBy, and SortOrder. A NextToken from a search with a different Filter, SortBy, or SortOrder returns ValidationException. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. Before the first PutInventoryConfiguration call, the operation returns ResourceNotFoundException. Until then, only the management account can call it; a delegated administrator receives AccessDeniedException.

        Args:
            filter (capo_acm.types.inventory_filter_statement.InventoryFilterStatement, optional): Which certificates to return. Omit it to return every certificate.
            sort_by (capo_acm.types.sort_field.SortField, optional): The field to sort by. Defaults to NOT_AFTER.
            sort_order (capo_acm.types.inventory_sort_order.InventorySortOrder, optional): The sort direction. Defaults to DESCENDING.
            max_results (int, optional): The maximum number of certificates to return, 1 to 100. Defaults to 25.
            next_token (str, optional): The NextToken from the previous response, to read the next page.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Find certificates for a domain that expire soon
            Certificates for example.com and its subdomains that expire before December 1, 2026. Results are soonest first, one per page.

            >>> await client.search_inventory(filter={'And': [{'Filter': {'Domain': {'Value': 'example.com', 'Match': 'IN_DOMAIN'}}}, {'Filter': {'NotAfter': {'Before': 1796083200}}}]}, sort_by='NOT_AFTER', sort_order='ASCENDING', max_results=1)
            Search before inventory is set up
            The organization has never called PutInventoryConfiguration.

            >>> await client.search_inventory()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.search_inventory_input.SearchInventoryInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.search_inventory_output.SearchInventoryOutput"
        ]:
            import capo_acm._operations.certificate_manager.search_inventory

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.search_inventory.async_search_inventory(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchInventory")
        )
        input_: capo_acm.types.search_inventory_input.SearchInventoryInput = {}
        if filter is not None:
            input_["filter"] = filter
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if sort_order is not None:
            input_["sort_order"] = sort_order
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

    async def iter_search_inventory(
        self,
        *,
        config_overrides: Optional[AsyncACMClientConfig] = None,
        filter: Optional[
            "capo_acm.types.inventory_filter_statement.InventoryFilterStatement"
        ] = None,
        sort_by: Optional["capo_acm.types.sort_field.SortField"] = None,
        sort_order: Optional[
            "capo_acm.types.inventory_sort_order.InventorySortOrder"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_acm.types.inventory_certificate.InventoryCertificate]":
        _token = next_token
        while True:
            _response = await self.search_inventory(
                config_overrides=config_overrides,
                filter=filter,
                sort_by=sort_by,
                sort_order=sort_order,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("certificates",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def tag_resource(
        self,
        *,
        resource_arn: "capo_acm.types.arn.Arn",
        tags: "capo_acm.types.tag_list.TagList",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Adds one or more tags to an ACM resource. Tags are labels that you can use to identify and organize your Amazon Web Services resources. Each tag consists of a <code>key</code> and an optional <code>value</code>.</p> <note> <p>Use this action for all ACM resource types except the <code>certificate</code> resource type. For certificate resources, use <a>AddTagsToCertificate</a> instead.</p> </note> <p>To remove one or more tags, use the <a>UntagResource</a> action. To view all of the tags that have been applied to a resource, use the <a>ListTagsForResource</a> action.</p>

        Args:
            resource_arn (str): <p>The ARN of the ACM resource to which the tag is to be applied.</p>
            tags (list[capo_acm.types.tag.Tag]): <p>The key-value pair that defines the tag to apply.</p>

        Raises:
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>A service quota has been exceeded.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.tag_resource

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_acm.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_acm.types.arn.Arn",
        tag_keys: "capo_acm.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Removes one or more tags from an ACM resource.</p> <note> <p>Use this action for all ACM resource types except the <code>certificate</code> resource type. For certificate resources, use <a>RemoveTagsFromCertificate</a> instead.</p> </note> <p>To add one or more tags, use the <a>TagResource</a> action. To view all of the tags that have been applied to a resource, use the <a>ListTagsForResource</a> action.</p>

        Args:
            resource_arn (str): <p>The ARN of the ACM resource from which the tag is to be removed.</p>
            tag_keys (list[str]): <p>The key of each tag to remove.</p>

        Raises:
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.untag_resource

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_acm.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_acme_domain_validation(
        self,
        *,
        acme_domain_validation_arn: "capo_acm.types.acme_domain_validation_arn.AcmeDomainValidationArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        prevalidation_options: Optional[
            "capo_acm.types.prevalidation_options.PrevalidationOptions"
        ] = None,
    ) -> None:
        """<p>Updates the prevalidation configuration of an existing domain validation.</p>

        Args:
            acme_domain_validation_arn (str): <p>The Amazon Resource Name (ARN) of the ACME domain validation to update.</p>
            prevalidation_options (capo_acm.types.prevalidation_options.PrevalidationOptions, optional): <p>The updated prevalidation options.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.update_acme_domain_validation_request.UpdateAcmeDomainValidationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.update_acme_domain_validation

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.update_acme_domain_validation.async_update_acme_domain_validation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAcmeDomainValidation")
        )
        input_: capo_acm.types.update_acme_domain_validation_request.UpdateAcmeDomainValidationRequest = {
            "acme_domain_validation_arn": acme_domain_validation_arn
        }
        if prevalidation_options is not None:
            input_["prevalidation_options"] = prevalidation_options

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_acme_endpoint(
        self,
        *,
        acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        authorization_behavior: Optional[
            "capo_acm.types.acme_authorization_behavior.AcmeAuthorizationBehavior"
        ] = None,
        contact: Optional["capo_acm.types.acme_contact.AcmeContact"] = None,
        certificate_authority: Optional[
            "capo_acm.types.certificate_authority.CertificateAuthority"
        ] = None,
    ) -> None:
        """<p>Updates the configuration of an existing ACME endpoint. You can change the authorization behavior, contact requirement, or certificate authority settings.</p>

        Args:
            acme_endpoint_arn (str): <p>The Amazon Resource Name (ARN) of the ACME endpoint to update.</p>
            authorization_behavior (capo_acm.types.acme_authorization_behavior.AcmeAuthorizationBehavior, optional): <p>The updated authorization behavior.</p>
            contact (capo_acm.types.acme_contact.AcmeContact, optional): <p>The updated contact requirement.</p>
            certificate_authority (capo_acm.types.certificate_authority.CertificateAuthority, optional): <p>The updated certificate authority configuration.</p>

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.update_acme_endpoint_request.UpdateAcmeEndpointRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.update_acme_endpoint

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.update_acme_endpoint.async_update_acme_endpoint(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAcmeEndpoint")
        )
        input_: capo_acm.types.update_acme_endpoint_request.UpdateAcmeEndpointRequest = {
            "acme_endpoint_arn": acme_endpoint_arn
        }
        if authorization_behavior is not None:
            input_["authorization_behavior"] = authorization_behavior
        if contact is not None:
            input_["contact"] = contact
        if certificate_authority is not None:
            input_["certificate_authority"] = certificate_authority

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_certificate_options(
        self,
        *,
        certificate_arn: "capo_acm.types.arn.Arn",
        options: "capo_acm.types.certificate_options.CertificateOptions",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> None:
        """<p>Updates certificate options. You can use this operation to change the domain validation method or specify whether to export your certificate. For more information, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/email-to-dns-migration.html">Migrate from email to DNS validation</a> and <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-exportable-certificates.html">Certificate Manager Exportable Managed Certificates</a>.</p>

        Args:
            certificate_arn (str): <p>ARN of the requested certificate to update. This must be of the form:</p> <p> <code>arn:aws:acm:us-east-1:<i>account</i>:certificate/<i>12345678-1234-1234-1234-123456789012</i> </code> </p>
            options (capo_acm.types.certificate_options.CertificateOptions): <p>Use to update the options for your certificate. Currently, you can change the domain validation method or specify whether to export your certificate. For more information about migrating from email to DNS validation, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/email-to-dns-migration.html">Migrate from email to DNS validation</a>.</p>

        Raises:
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.invalid_arn_exception.InvalidArnException: <p>The requested Amazon Resource Name (ARN) does not refer to an existing resource.</p>
            capo_acm.errors.invalid_state_exception.InvalidStateException: <p>Processing has reached an invalid state.</p>
            capo_acm.errors.limit_exceeded_exception.LimitExceededException: <p>An ACM quota has been exceeded.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.update_certificate_options_request.UpdateCertificateOptionsRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_acm._operations.certificate_manager.update_certificate_options

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.update_certificate_options.async_update_certificate_options(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateCertificateOptions")
        )
        input_: capo_acm.types.update_certificate_options_request.UpdateCertificateOptionsRequest = {
            "certificate_arn": certificate_arn,
            "options": options,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_member_certificate_authority(
        self,
        *,
        certificate_authority_arn: "capo_acm.types.member_certificate_authority_arn.MemberCertificateAuthorityArn",
        config_overrides: Optional[AsyncACMClientConfig] = None,
        status: Optional[
            "capo_acm.types.private_ca_certificate_authority_status.PrivateCaCertificateAuthorityStatus"
        ] = None,
        revocation_configuration: Optional[
            "capo_acm.types.private_ca_revocation_configuration.PrivateCaRevocationConfiguration"
        ] = None,
    ) -> "capo_acm.types.update_member_certificate_authority_output.UpdateMemberCertificateAuthorityOutput":
        """Updates the status or the revocation configuration of a private certificate authority (CA) in a member account of the caller's organization. AWS Private Certificate Authority (AWS Private CA) applies the rules of its UpdateCertificateAuthority operation, including which status changes and revocation settings it accepts. For details, see UpdateCertificateAuthority in the AWS Private CA API Reference. A parameter you omit is not sent to AWS Private CA, so that setting is unchanged. AWS Private CA writes CRLs to the Amazon S3 bucket named by S3BucketName in its own CrlConfiguration, which you set with AWS Private CA in the member account. The caller must be the organization's management account or its delegated administrator. The operation acts in the member account and Region that the certificate authority ARN names. It returns AccessDeniedException in these cases, and, except where noted, the message names the unmet condition: - The caller's account is not in an organization, or the organization is not active in AWS Certificate Manager. - The caller is neither the management account nor the delegated administrator. - The certificate authority is in the caller's own account. Call the AWS Private CA operation in that account instead. - The organization has no certificate inventory configuration. - Certificate actions for organizations are turned off. Certificate actions are the operations that act on certificates and certificate authorities in member accounts. Turn them on with LifecycleManagement in PutInventoryConfiguration. - The certificate authority's Region is outside the RegionalScope of the configuration. - The certificate authority's account is not an active member of the organization, or is outside the AccountScope of the configuration. - The Regions enabled for the certificate authority's account are not recorded yet. - AWS Certificate Manager is not authorized to act in the certificate authority's account, because the account is not in the organization or access setup there has not finished. If member operations are not available in the Region you call, the operation returns AccessDeniedException with the message Unauthorized, before any of the checks above. An ARN that is malformed, does not name an AWS Private CA certificate authority, is in another partition, or names an unknown Region also returns AccessDeniedException with the message Unauthorized. A call outside the organization's home Region returns ResourceNotFoundException, and the message names the home Region. A certificate authority ARN whose Region is not enabled for its account, or where AWS Private CA is not available, returns ValidationException. A certificate authority ARN that is too long for the operation to act on, even within the length limit of CertificateAuthorityArn, also returns ValidationException. Errors that AWS Private CA returns in the member account are returned as these errors: - ResourceNotFoundException: AWS Private CA did not find the certificate authority. - ConflictException: AWS Private CA reports a conflict, such as a certificate authority state that does not allow the change. - ValidationException: AWS Private CA rejects the request, or reports that a quota is reached. - ThrottlingException: AWS Private CA throttles the call. Any other error returns InternalServerException.

        Args:
            certificate_authority_arn (str): The ARN of the certificate authority to update.
            status (capo_acm.types.private_ca_certificate_authority_status.PrivateCaCertificateAuthorityStatus, optional): The status to set. If you omit it, the status is unchanged. AWS Private Certificate Authority (AWS Private CA) decides which values it accepts; see UpdateCertificateAuthority in the AWS Private CA API Reference.
            revocation_configuration (capo_acm.types.private_ca_revocation_configuration.PrivateCaRevocationConfiguration, optional): The revocation configuration to set. If you omit it, the configuration is unchanged.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Disable a certificate authority in a member account
            The delegated administrator stops the certificate authority in account 444455556666 from issuing certificates.

            >>> await client.update_member_certificate_authority(certificate_authority_arn='arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012', status='DISABLED')
            Update a certificate authority that does not exist
            AWS Private CA in the member account has no certificate authority with this ARN.

            >>> await client.update_member_certificate_authority(certificate_authority_arn='arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012', revocation_configuration={'OcspConfiguration': {'Enabled': True}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.update_member_certificate_authority_input.UpdateMemberCertificateAuthorityInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.update_member_certificate_authority_output.UpdateMemberCertificateAuthorityOutput"
        ]:
            import capo_acm._operations.certificate_manager.update_member_certificate_authority

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.update_member_certificate_authority.async_update_member_certificate_authority(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateMemberCertificateAuthority")
        )
        input_: capo_acm.types.update_member_certificate_authority_input.UpdateMemberCertificateAuthorityInput = {
            "certificate_authority_arn": certificate_authority_arn
        }
        if status is not None:
            input_["status"] = status
        if revocation_configuration is not None:
            input_["revocation_configuration"] = revocation_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_member_certificate_options(
        self,
        *,
        certificate_arn: "capo_acm.types.member_certificate_arn.MemberCertificateArn",
        options: "capo_acm.types.acm_certificate_options.AcmCertificateOptions",
        config_overrides: Optional[AsyncACMClientConfig] = None,
    ) -> "capo_acm.types.update_member_certificate_options_output.UpdateMemberCertificateOptionsOutput":
        """Updates the options of an AWS Certificate Manager (ACM) certificate in a member account of the caller's organization. ACM applies the rules of its UpdateCertificateOptions operation, including which options can change after a certificate is created. For details, see UpdateCertificateOptions in the AWS Certificate Manager API Reference. An option you omit is not sent to ACM, so it is unchanged. A request that sets neither Export nor ValidationMethod returns ValidationException. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see RenewMemberCertificate.

        Args:
            certificate_arn (str): The ARN of the certificate to update.
            options (capo_acm.types.acm_certificate_options.AcmCertificateOptions): The options to set. Set at least one. An option you omit is not sent to ACM, so it is unchanged.

        Raises:
            capo_acm.errors.access_denied_exception.AccessDeniedException: <p>You do not have access required to perform this action.</p>
            capo_acm.errors.conflict_exception.ConflictException: <p>You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.</p>
            capo_acm.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception, or failure.</p>
            capo_acm.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified certificate cannot be found in the caller's account or the caller's account cannot be found.</p>
            capo_acm.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a quota.</p>
            capo_acm.errors.validation_exception.ValidationException: <p>The supplied input failed to satisfy constraints of an Amazon Web Services service.</p>
            capo_acm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Move a certificate in a member account to DNS validation
            The certificate in account 444455556666 uses email validation, and the delegated administrator moves it to DNS validation.

            >>> await client.update_member_certificate_options(certificate_arn='arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222', options={'ValidationMethod': 'DNS'})
            Update the options of a certificate that does not exist
            ACM in the member account has no certificate with this ARN.

            >>> await client.update_member_certificate_options(certificate_arn='arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222', options={'ValidationMethod': 'DNS'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_acm.types.update_member_certificate_options_input.UpdateMemberCertificateOptionsInput]",
        ) -> AsyncOperationResponse[
            "capo_acm.types.update_member_certificate_options_output.UpdateMemberCertificateOptionsOutput"
        ]:
            import capo_acm._operations.certificate_manager.update_member_certificate_options

            (
                output,
                http_response,
            ) = await capo_acm._operations.certificate_manager.update_member_certificate_options.async_update_member_certificate_options(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateMemberCertificateOptions")
        )
        input_: capo_acm.types.update_member_certificate_options_input.UpdateMemberCertificateOptionsInput = {
            "certificate_arn": certificate_arn,
            "options": options,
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
