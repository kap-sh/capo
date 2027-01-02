"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#PartnerCentralAccount``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_partnercentral_account._auth._signers
import capo_partnercentral_account._auth._sigv4
from capo_partnercentral_account._auth._identity import Credentials
from capo_partnercentral_account._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_partnercentral_account._auth._zapros_handler import AuthMiddleware
from capo_partnercentral_account._pagination import resolve_path as _resolve_path
from capo_partnercentral_account._resources.partner_central_account.business_plan import (
    AsyncBusinessPlan,
)
from capo_partnercentral_account._resources.partner_central_account.connection_invitation import (
    AsyncConnectionInvitation,
)
from capo_partnercentral_account._resources.partner_central_account.connection_preferences import (
    AsyncConnectionPreferences,
)
from capo_partnercentral_account._resources.partner_central_account.connection_resource import (
    AsyncConnectionResource,
)
from capo_partnercentral_account._resources.partner_central_account.partner import (
    AsyncPartner,
)
from capo_partnercentral_account._services._aws_config import aaws_config
from capo_partnercentral_account._services._pipeline import (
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
    import capo_partnercentral_account.types.accept_connection_invitation_request
    import capo_partnercentral_account.types.accept_connection_invitation_response
    import capo_partnercentral_account.types.access_type
    import capo_partnercentral_account.types.alliance_lead_contact
    import capo_partnercentral_account.types.analysis_document
    import capo_partnercentral_account.types.associate_aws_training_certification_email_domain_request
    import capo_partnercentral_account.types.associate_aws_training_certification_email_domain_response
    import capo_partnercentral_account.types.associate_business_plan_request
    import capo_partnercentral_account.types.associate_business_plan_response
    import capo_partnercentral_account.types.association_resource_identifier
    import capo_partnercentral_account.types.association_summary
    import capo_partnercentral_account.types.attachment_summary
    import capo_partnercentral_account.types.aws_engagement
    import capo_partnercentral_account.types.business_plan_attachment_import_task
    import capo_partnercentral_account.types.business_plan_attachment_import_task_id
    import capo_partnercentral_account.types.business_plan_history_entry
    import capo_partnercentral_account.types.business_plan_history_scope
    import capo_partnercentral_account.types.business_plan_identifier
    import capo_partnercentral_account.types.business_plan_item_detail
    import capo_partnercentral_account.types.business_plan_item_id
    import capo_partnercentral_account.types.business_plan_item_id_list
    import capo_partnercentral_account.types.business_plan_item_keyword_list
    import capo_partnercentral_account.types.business_plan_item_name
    import capo_partnercentral_account.types.business_plan_item_owner
    import capo_partnercentral_account.types.business_plan_item_stage
    import capo_partnercentral_account.types.business_plan_item_status
    import capo_partnercentral_account.types.business_plan_item_summary
    import capo_partnercentral_account.types.business_plan_item_type
    import capo_partnercentral_account.types.business_plan_location
    import capo_partnercentral_account.types.business_plan_name
    import capo_partnercentral_account.types.business_plan_status
    import capo_partnercentral_account.types.business_plan_submission_task
    import capo_partnercentral_account.types.business_plan_submission_task_id
    import capo_partnercentral_account.types.business_plan_summary
    import capo_partnercentral_account.types.cancel_business_plan_request
    import capo_partnercentral_account.types.cancel_business_plan_response
    import capo_partnercentral_account.types.cancel_business_plan_submission_task_request
    import capo_partnercentral_account.types.cancel_business_plan_submission_task_response
    import capo_partnercentral_account.types.cancel_connection_invitation_request
    import capo_partnercentral_account.types.cancel_connection_invitation_response
    import capo_partnercentral_account.types.cancel_connection_request
    import capo_partnercentral_account.types.cancel_connection_response
    import capo_partnercentral_account.types.cancel_profile_update_task_request
    import capo_partnercentral_account.types.cancel_profile_update_task_response
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.client_token
    import capo_partnercentral_account.types.connection_id
    import capo_partnercentral_account.types.connection_invitation_id
    import capo_partnercentral_account.types.connection_invitation_summary
    import capo_partnercentral_account.types.connection_summary
    import capo_partnercentral_account.types.connection_type
    import capo_partnercentral_account.types.connection_type_filter
    import capo_partnercentral_account.types.create_business_plan_item_request
    import capo_partnercentral_account.types.create_business_plan_item_response
    import capo_partnercentral_account.types.create_business_plan_request
    import capo_partnercentral_account.types.create_business_plan_response
    import capo_partnercentral_account.types.create_connection_invitation_request
    import capo_partnercentral_account.types.create_connection_invitation_response
    import capo_partnercentral_account.types.create_partner_request
    import capo_partnercentral_account.types.create_partner_response
    import capo_partnercentral_account.types.date_time
    import capo_partnercentral_account.types.delete_business_plan_attachment_request
    import capo_partnercentral_account.types.delete_business_plan_attachment_response
    import capo_partnercentral_account.types.delete_business_plan_item_request
    import capo_partnercentral_account.types.delete_business_plan_item_response
    import capo_partnercentral_account.types.disassociate_aws_training_certification_email_domain_request
    import capo_partnercentral_account.types.disassociate_aws_training_certification_email_domain_response
    import capo_partnercentral_account.types.disassociate_business_plan_request
    import capo_partnercentral_account.types.disassociate_business_plan_response
    import capo_partnercentral_account.types.domain_name
    import capo_partnercentral_account.types.email
    import capo_partnercentral_account.types.email_verification_code
    import capo_partnercentral_account.types.file_name
    import capo_partnercentral_account.types.file_url
    import capo_partnercentral_account.types.get_alliance_lead_contact_request
    import capo_partnercentral_account.types.get_alliance_lead_contact_response
    import capo_partnercentral_account.types.get_business_plan_attachment_import_task_request
    import capo_partnercentral_account.types.get_business_plan_attachment_import_task_response
    import capo_partnercentral_account.types.get_business_plan_attachment_request
    import capo_partnercentral_account.types.get_business_plan_attachment_response
    import capo_partnercentral_account.types.get_business_plan_item_request
    import capo_partnercentral_account.types.get_business_plan_item_response
    import capo_partnercentral_account.types.get_business_plan_item_schema_request
    import capo_partnercentral_account.types.get_business_plan_item_schema_response
    import capo_partnercentral_account.types.get_business_plan_request
    import capo_partnercentral_account.types.get_business_plan_response
    import capo_partnercentral_account.types.get_business_plan_settings_request
    import capo_partnercentral_account.types.get_business_plan_settings_response
    import capo_partnercentral_account.types.get_business_plan_submission_task_request
    import capo_partnercentral_account.types.get_business_plan_submission_task_response
    import capo_partnercentral_account.types.get_connection_invitation_request
    import capo_partnercentral_account.types.get_connection_invitation_response
    import capo_partnercentral_account.types.get_connection_preferences_request
    import capo_partnercentral_account.types.get_connection_preferences_response
    import capo_partnercentral_account.types.get_connection_request
    import capo_partnercentral_account.types.get_connection_response
    import capo_partnercentral_account.types.get_partner_request
    import capo_partnercentral_account.types.get_partner_response
    import capo_partnercentral_account.types.get_profile_update_task_request
    import capo_partnercentral_account.types.get_profile_update_task_response
    import capo_partnercentral_account.types.get_profile_visibility_request
    import capo_partnercentral_account.types.get_profile_visibility_response
    import capo_partnercentral_account.types.get_qualifications_association_details_request
    import capo_partnercentral_account.types.get_qualifications_association_details_response
    import capo_partnercentral_account.types.get_qualifications_association_task_request
    import capo_partnercentral_account.types.get_qualifications_association_task_response
    import capo_partnercentral_account.types.get_qualifications_disassociation_task_request
    import capo_partnercentral_account.types.get_qualifications_disassociation_task_response
    import capo_partnercentral_account.types.get_verification_request
    import capo_partnercentral_account.types.get_verification_response
    import capo_partnercentral_account.types.invitation_status
    import capo_partnercentral_account.types.list_business_plan_associations_request
    import capo_partnercentral_account.types.list_business_plan_associations_response
    import capo_partnercentral_account.types.list_business_plan_attachment_import_tasks_request
    import capo_partnercentral_account.types.list_business_plan_attachment_import_tasks_response
    import capo_partnercentral_account.types.list_business_plan_attachments_request
    import capo_partnercentral_account.types.list_business_plan_attachments_response
    import capo_partnercentral_account.types.list_business_plan_history_request
    import capo_partnercentral_account.types.list_business_plan_history_response
    import capo_partnercentral_account.types.list_business_plan_items_request
    import capo_partnercentral_account.types.list_business_plan_items_response
    import capo_partnercentral_account.types.list_business_plan_submission_tasks_request
    import capo_partnercentral_account.types.list_business_plan_submission_tasks_response
    import capo_partnercentral_account.types.list_business_plans_request
    import capo_partnercentral_account.types.list_business_plans_response
    import capo_partnercentral_account.types.list_connection_invitations_request
    import capo_partnercentral_account.types.list_connection_invitations_response
    import capo_partnercentral_account.types.list_connections_request
    import capo_partnercentral_account.types.list_connections_response
    import capo_partnercentral_account.types.list_partners_request
    import capo_partnercentral_account.types.list_partners_response
    import capo_partnercentral_account.types.list_tags_for_resource_request
    import capo_partnercentral_account.types.list_tags_for_resource_response
    import capo_partnercentral_account.types.max_results
    import capo_partnercentral_account.types.next_token
    import capo_partnercentral_account.types.participant_identifier
    import capo_partnercentral_account.types.participant_identifier_list
    import capo_partnercentral_account.types.participant_type
    import capo_partnercentral_account.types.partner_identifier
    import capo_partnercentral_account.types.partner_summary
    import capo_partnercentral_account.types.primary_solution_type
    import capo_partnercentral_account.types.profile_task_id
    import capo_partnercentral_account.types.profile_visibility
    import capo_partnercentral_account.types.put_alliance_lead_contact_request
    import capo_partnercentral_account.types.put_alliance_lead_contact_response
    import capo_partnercentral_account.types.put_business_plan_settings_request
    import capo_partnercentral_account.types.put_business_plan_settings_response
    import capo_partnercentral_account.types.put_profile_visibility_request
    import capo_partnercentral_account.types.put_profile_visibility_response
    import capo_partnercentral_account.types.qualifications_association_partner
    import capo_partnercentral_account.types.reject_connection_invitation_request
    import capo_partnercentral_account.types.reject_connection_invitation_response
    import capo_partnercentral_account.types.revision
    import capo_partnercentral_account.types.send_email_verification_code_request
    import capo_partnercentral_account.types.send_email_verification_code_response
    import capo_partnercentral_account.types.sensitive_unicode_string
    import capo_partnercentral_account.types.start_business_plan_attachment_import_task_request
    import capo_partnercentral_account.types.start_business_plan_attachment_import_task_response
    import capo_partnercentral_account.types.start_business_plan_submission_task_request
    import capo_partnercentral_account.types.start_business_plan_submission_task_response
    import capo_partnercentral_account.types.start_profile_update_task_request
    import capo_partnercentral_account.types.start_profile_update_task_response
    import capo_partnercentral_account.types.start_qualifications_association_task_request
    import capo_partnercentral_account.types.start_qualifications_association_task_response
    import capo_partnercentral_account.types.start_qualifications_disassociation_task_request
    import capo_partnercentral_account.types.start_qualifications_disassociation_task_response
    import capo_partnercentral_account.types.start_verification_request
    import capo_partnercentral_account.types.start_verification_response
    import capo_partnercentral_account.types.tag_key_list
    import capo_partnercentral_account.types.tag_list
    import capo_partnercentral_account.types.tag_resource_request
    import capo_partnercentral_account.types.tag_resource_response
    import capo_partnercentral_account.types.taggable_resource_arn
    import capo_partnercentral_account.types.task_details
    import capo_partnercentral_account.types.unicode_string_including_new_line
    import capo_partnercentral_account.types.untag_resource_request
    import capo_partnercentral_account.types.untag_resource_response
    import capo_partnercentral_account.types.update_business_plan_item_request
    import capo_partnercentral_account.types.update_business_plan_item_response
    import capo_partnercentral_account.types.update_business_plan_request
    import capo_partnercentral_account.types.update_business_plan_response
    import capo_partnercentral_account.types.update_connection_preferences_request
    import capo_partnercentral_account.types.update_connection_preferences_response
    import capo_partnercentral_account.types.verification_details
    import capo_partnercentral_account.types.verification_type


class AsyncPartnerCentralAccountClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncPartnerCentralAccountClient:
    """A client for the ``PartnerCentralAccount`` service.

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
        self._config = AsyncPartnerCentralAccountClientConfig(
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
        self.business_plan = AsyncBusinessPlan(self)
        self.connection_invitation = AsyncConnectionInvitation(self)
        self.connection_preferences = AsyncConnectionPreferences(self)
        self.connection_resource = AsyncConnectionResource(self)
        self.partner = AsyncPartner(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncPartnerCentralAccountClientConfig = config_overrides or {}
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

    async def get_business_plan_settings(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_business_plan_settings_response.GetBusinessPlanSettingsResponse":
        """<p>Returns your business plan settings for a catalog, including whether you allow AWS to make changes to your business plans. If you have never turned on AWS engagement in the catalog, <code>AllowAwsEngagement</code> is <code>DISABLED</code>.</p>

        Args:
            catalog (str): <p>The catalog to get the settings for. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get the business plan settings of a catalog

            >>> await client.get_business_plan_settings(catalog='AWS')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_business_plan_settings_request.GetBusinessPlanSettingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_business_plan_settings_response.GetBusinessPlanSettingsResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_business_plan_settings

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_business_plan_settings.async_get_business_plan_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBusinessPlanSettings")
        )
        input_: capo_partnercentral_account.types.get_business_plan_settings_request.GetBusinessPlanSettingsRequest = {
            "catalog": catalog
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_verification(
        self,
        *,
        verification_type: "capo_partnercentral_account.types.verification_type.VerificationType",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_verification_response.GetVerificationResponse":
        """<p>Retrieves the current status and details of a verification process for a partner account. This operation allows partners to check the progress and results of business or registrant verification processes.</p>

        Args:
            verification_type (capo_partnercentral_account.types.verification_type.VerificationType): <p>The type of verification to retrieve information for. Valid values include business verification for company registration details and registrant verification for individual identity confirmation.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_verification_request.GetVerificationRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_verification_response.GetVerificationResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_verification

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_verification.async_get_verification(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.get_verification_response.GetVerificationResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.get_verification_response

            return capo_partnercentral_account.types.get_verification_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetVerification", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.get_verification_request.GetVerificationRequest = {
            "verification_type": verification_type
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
        resource_arn: "capo_partnercentral_account.types.taggable_resource_arn.TaggableResourceArn",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists all tags associated with a specific AWS Partner Central Account resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to list tags for.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_partnercentral_account.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_business_plan_settings(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        allow_aws_engagement: Optional[
            "capo_partnercentral_account.types.aws_engagement.AwsEngagement"
        ] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.put_business_plan_settings_response.PutBusinessPlanSettingsResponse":
        """<p>Updates your business plan settings for a catalog. To allow AWS to make changes to your business plans in the catalog, set <code>AllowAwsEngagement</code> to <code>ENABLED</code>. To stop allowing changes, set it to <code>DISABLED</code>. The setting doesn't affect AWS access to view your plans.</p> <p>AWS can make changes only when your account also has the <code>AWSServiceRoleForPartnerCentralAccount</code> service-linked role. This operation doesn't create the role. For more information, see <a href="https://docs.aws.amazon.com/partner-central/latest/getting-started/using-roles-for-partner-central-account.html">Managing service-linked roles for business plans</a> in the <i>AWS Partner Central Getting Started Guide</i>.</p>

        Args:
            catalog (str): <p>The catalog to update the settings for. The setting applies only to this catalog. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            allow_aws_engagement (capo_partnercentral_account.types.aws_engagement.AwsEngagement, optional): <p>Specifies whether you allow AWS to make changes to your business plans in the catalog. If you don't provide a value, the current value doesn't change.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Allow AWS to engage on business plans in a catalog

            >>> await client.put_business_plan_settings(catalog='AWS', allow_aws_engagement='ENABLED', client_token='enable-aws-engagement-v1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.put_business_plan_settings_request.PutBusinessPlanSettingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.put_business_plan_settings_response.PutBusinessPlanSettingsResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.put_business_plan_settings

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.put_business_plan_settings.async_put_business_plan_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutBusinessPlanSettings")
        )
        input_: capo_partnercentral_account.types.put_business_plan_settings_request.PutBusinessPlanSettingsRequest = {
            "catalog": catalog
        }
        if allow_aws_engagement is not None:
            input_["allow_aws_engagement"] = allow_aws_engagement
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def send_email_verification_code(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        email: "capo_partnercentral_account.types.email.Email",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.send_email_verification_code_response.SendEmailVerificationCodeResponse":
        """<p>Sends an email verification code to the specified email address for account verification purposes.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            email (str): <p>The email address to send the verification code to.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.send_email_verification_code_request.SendEmailVerificationCodeRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.send_email_verification_code_response.SendEmailVerificationCodeResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.send_email_verification_code

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.send_email_verification_code.async_send_email_verification_code(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SendEmailVerificationCode")
        )
        input_: capo_partnercentral_account.types.send_email_verification_code_request.SendEmailVerificationCodeRequest = {
            "catalog": catalog,
            "email": email,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_verification(
        self,
        *,
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
        verification_details: Optional[
            "capo_partnercentral_account.types.verification_details.VerificationDetails"
        ] = None,
    ) -> "capo_partnercentral_account.types.start_verification_response.StartVerificationResponse":
        """<p>Initiates a new verification process for a partner account. This operation begins the verification workflow for either business registration or individual registrant identity verification as required by AWS Partner Central.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This prevents duplicate verification processes from being started accidentally.</p>
            verification_details (capo_partnercentral_account.types.verification_details.VerificationDetails, optional): <p>The specific details required for the verification process, including business information for business verification or personal information for registrant verification.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.start_verification_request.StartVerificationRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.start_verification_response.StartVerificationResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.start_verification

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.start_verification.async_start_verification(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.start_verification_request.StartVerificationRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.start_verification_request

            return capo_partnercentral_account.types.start_verification_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_account.types.start_verification_response.StartVerificationResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.start_verification_response

            return capo_partnercentral_account.types.start_verification_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "StartVerification",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_account.types.start_verification_request.StartVerificationRequest = {}
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if verification_details is not None:
            input_["verification_details"] = verification_details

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
        resource_arn: "capo_partnercentral_account.types.taggable_resource_arn.TaggableResourceArn",
        tags: "capo_partnercentral_account.types.tag_list.TagList",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.tag_resource_response.TagResourceResponse":
        """<p>Adds or updates tags for a specified AWS Partner Central Account resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to tag.</p>
            tags (list[capo_partnercentral_account.types.tag.Tag]): <p>A list of tags to add or update for the specified resource.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.tag_resource

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_partnercentral_account.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_partnercentral_account.types.taggable_resource_arn.TaggableResourceArn",
        tag_keys: "capo_partnercentral_account.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes specified tags from an AWS Partner Central Account resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to remove tags from.</p>
            tag_keys (list[str]): <p>A list of tag keys to remove from the specified resource.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.untag_resource

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_partnercentral_account.types.untag_resource_request.UntagResourceRequest = {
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

    async def create_business_plan(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        name: "capo_partnercentral_account.types.business_plan_name.BusinessPlanName",
        location: "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
        ended_at: Optional[
            "capo_partnercentral_account.types.date_time.DateTime"
        ] = None,
        analysis_document: Optional[
            "capo_partnercentral_account.types.analysis_document.AnalysisDocument"
        ] = None,
        tags: Optional["capo_partnercentral_account.types.tag_list.TagList"] = None,
    ) -> "capo_partnercentral_account.types.create_business_plan_response.CreateBusinessPlanResponse":
        """<p>Creates a business plan in <code>DRAFT</code> status. The UTC calendar year of <code>EndedAt</code> is the plan year, and it must be the current year or the next year. Plan names must be unique in your account for each catalog. If you don't provide an <code>AnalysisDocument</code>, the plan starts with a narrative template.</p> <p>The <i>Rate of business plans per account per year</i> quota limits how many business plans you can create each year. For more information, see <a href="https://docs.aws.amazon.com/partner-central/latest/developer-guide/account-quotas.html">Quotas for the AWS Partner Central Account API</a>. For more information about business plans, see <a href="https://docs.aws.amazon.com/partner-central/latest/developer-guide/working-with-business-plans-api.html">Working with business plans</a> in the <i>AWS Partner Central Developer Guide</i>.</p>

        Args:
            catalog (str): <p>The catalog to create the business plan in. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>
            name (str): <p>The name of the business plan. It must be unique among your business plans in the catalog, including canceled and completed plans.</p>
            ended_at (datetime.datetime, optional): <p>The end date of the business plan. You must provide this value. Its UTC calendar year is the plan year, which must be the current year or the next year.</p>
            location (capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation): <p>The location that the business plan covers. Locations have four levels: <code>GLOBAL</code>, a geographic region such as <code>NORTH_AMERICA</code>, a sub-region such as <code>CANADA_SUB_REGION</code>, and a country, as an ISO 3166-1 alpha-2 code such as <code>CA</code>. Each level contains the levels below it.</p>
            analysis_document (str, optional): <p>The narrative of the business plan, as Markdown text. If you don't provide it, the plan starts with a narrative template.</p>
            tags (list[capo_partnercentral_account.types.tag.Tag], optional): <p>The tags to add to the business plan. Business plan responses don't include tags. To get a plan's tags, call <code>ListTagsForResource</code>.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a business plan

            >>> await client.create_business_plan(catalog='AWS', client_token='create-bp-2026-anycompany-growth', name='AnyCompany FY2026 Growth Plan', ended_at='2026-12-31T00:00:00.000Z', location='US', tags=[{'Key': 'team', 'Value': 'partner-growth'}, {'Key': 'fiscal-year', 'Value': '2026'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.create_business_plan_request.CreateBusinessPlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.create_business_plan_response.CreateBusinessPlanResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.create_business_plan

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.create_business_plan.async_create_business_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.create_business_plan_request.CreateBusinessPlanRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.create_business_plan_request

            return capo_partnercentral_account.types.create_business_plan_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_account.types.create_business_plan_response.CreateBusinessPlanResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.create_business_plan_response

            return capo_partnercentral_account.types.create_business_plan_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateBusinessPlan",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_account.types.create_business_plan_request.CreateBusinessPlanRequest = {
            "catalog": catalog,
            "name": name,
            "location": location,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if ended_at is not None:
            input_["ended_at"] = ended_at
        if analysis_document is not None:
            input_["analysis_document"] = analysis_document
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_business_plan(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_business_plan_response.GetBusinessPlanResponse":
        """<p>Returns the details of a business plan. To get the plan's items, attachments, and change history, call <code>ListBusinessPlanItems</code>, <code>ListBusinessPlanAttachments</code>, and <code>ListBusinessPlanHistory</code>.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a business plan

            >>> await client.get_business_plan(catalog='AWS', identifier='bp-7fkq2mxd4hzna')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_business_plan_request.GetBusinessPlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_business_plan_response.GetBusinessPlanResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_business_plan

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_business_plan.async_get_business_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.get_business_plan_response.GetBusinessPlanResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.get_business_plan_response

            return capo_partnercentral_account.types.get_business_plan_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetBusinessPlan", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.get_business_plan_request.GetBusinessPlanRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_business_plan(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        name: Optional[
            "capo_partnercentral_account.types.business_plan_name.BusinessPlanName"
        ] = None,
        ended_at: Optional[
            "capo_partnercentral_account.types.date_time.DateTime"
        ] = None,
        location: Optional[
            "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
        ] = None,
        analysis_document: Optional[
            "capo_partnercentral_account.types.analysis_document.AnalysisDocument"
        ] = None,
    ) -> "capo_partnercentral_account.types.update_business_plan_response.UpdateBusinessPlanResponse":
        """<p>Updates a business plan and returns the updated plan. Only the fields that you provide change. The plan must be in <code>DRAFT</code> or <code>ACTIVE</code> status. If you change <code>EndedAt</code>, the new end date must be in the same UTC calendar year as the current one.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            name (str, optional): <p>The new name of the business plan. It must be unique among your business plans in the catalog.</p>
            ended_at (datetime.datetime, optional): <p>The new end date of the business plan. It must be in the same UTC calendar year as the current end date.</p>
            location (capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation, optional): <p>The new location of the business plan. It must be the same as, or contain, the location of every item in the plan. For example, if an item's location is <code>CANADA_SUB_REGION</code>, the plan's location must be <code>CANADA_SUB_REGION</code>, <code>NORTH_AMERICA</code>, or <code>GLOBAL</code>.</p>
            analysis_document (str, optional): <p>The new narrative of the business plan, as Markdown text. It replaces the current narrative.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Rename a business plan and change its location

            >>> await client.update_business_plan(catalog='AWS', identifier='bp-7fkq2mxd4hzna', name='AnyCompany FY2026 Growth Plan (Revised)', location='NORTH_AMERICA')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.update_business_plan_request.UpdateBusinessPlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.update_business_plan_response.UpdateBusinessPlanResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.update_business_plan

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.update_business_plan.async_update_business_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.update_business_plan_request.UpdateBusinessPlanRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.update_business_plan_request

            return capo_partnercentral_account.types.update_business_plan_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_account.types.update_business_plan_response.UpdateBusinessPlanResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.update_business_plan_response

            return capo_partnercentral_account.types.update_business_plan_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateBusinessPlan",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_account.types.update_business_plan_request.UpdateBusinessPlanRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }
        if name is not None:
            input_["name"] = name
        if ended_at is not None:
            input_["ended_at"] = ended_at
        if location is not None:
            input_["location"] = location
        if analysis_document is not None:
            input_["analysis_document"] = analysis_document

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_business_plans(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        status: Optional[
            "capo_partnercentral_account.types.business_plan_status.BusinessPlanStatus"
        ] = None,
        name: Optional[
            "capo_partnercentral_account.types.business_plan_name.BusinessPlanName"
        ] = None,
        location: Optional[
            "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
        ] = None,
        ended_after: Optional[
            "capo_partnercentral_account.types.date_time.DateTime"
        ] = None,
        ended_before: Optional[
            "capo_partnercentral_account.types.date_time.DateTime"
        ] = None,
    ) -> "capo_partnercentral_account.types.list_business_plans_response.ListBusinessPlansResponse":
        """<p>Lists your business plans in a catalog, most recently updated first. You can filter the results by status, name, location, and end date. If the response includes <code>NextToken</code>, call the operation again with that token to get the next page.</p>

        Args:
            catalog (str): <p>The catalog to list business plans in. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of results to return in one page. The default is 25.</p>
            next_token (str, optional): <p>The token for the next page of results, from a previous response.</p>
            status (capo_partnercentral_account.types.business_plan_status.BusinessPlanStatus, optional): <p>Lists only plans with this status.</p>
            name (str, optional): <p>Lists only plans whose name contains this text. The match isn't case sensitive.</p>
            location (capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation, optional): <p>Lists only plans with exactly this location. A geographic region such as <code>NORTH_AMERICA</code> doesn't match plans whose location is a sub-region or country in that region.</p>
            ended_after (datetime.datetime, optional): <p>Lists only plans whose end date is on or after this date and time.</p>
            ended_before (datetime.datetime, optional): <p>Lists only plans whose end date is before this date and time.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List draft business plans for a location

            >>> await client.list_business_plans(catalog='AWS', max_results=2, status='DRAFT', location='NORTH_AMERICA')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_business_plans_request.ListBusinessPlansRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_business_plans_response.ListBusinessPlansResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_business_plans

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_business_plans.async_list_business_plans(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBusinessPlans")
        )
        input_: capo_partnercentral_account.types.list_business_plans_request.ListBusinessPlansRequest = {
            "catalog": catalog
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if status is not None:
            input_["status"] = status
        if name is not None:
            input_["name"] = name
        if location is not None:
            input_["location"] = location
        if ended_after is not None:
            input_["ended_after"] = ended_after
        if ended_before is not None:
            input_["ended_before"] = ended_before

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_business_plans(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        status: Optional[
            "capo_partnercentral_account.types.business_plan_status.BusinessPlanStatus"
        ] = None,
        name: Optional[
            "capo_partnercentral_account.types.business_plan_name.BusinessPlanName"
        ] = None,
        location: Optional[
            "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
        ] = None,
        ended_after: Optional[
            "capo_partnercentral_account.types.date_time.DateTime"
        ] = None,
        ended_before: Optional[
            "capo_partnercentral_account.types.date_time.DateTime"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.business_plan_summary.BusinessPlanSummary]":
        _token = next_token
        while True:
            _response = await self.list_business_plans(
                config_overrides=config_overrides,
                catalog=catalog,
                max_results=max_results,
                next_token=_token,
                status=status,
                name=name,
                location=location,
                ended_after=ended_after,
                ended_before=ended_before,
            )
            _page = _resolve_path(_response, ("business_plan_summary_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_business_plan(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        plan_item_id: "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId",
        association_resource_identifier: "capo_partnercentral_account.types.association_resource_identifier.AssociationResourceIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.associate_business_plan_response.AssociateBusinessPlanResponse":
        """<p>Links an item in a business plan to an opportunity or a campaign in AWS Partner Central. If the link already exists, the request succeeds without changing anything. You can link items in a plan of any status, and each item can have up to 20 associations.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            plan_item_id (str): <p>The ID of the business plan item to link.</p>
            association_resource_identifier (str): <p>The Amazon Resource Name (ARN) of the opportunity or campaign to link to the item. Its catalog must match <code>Catalog</code>.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Associate an opportunity with a business plan item

            >>> await client.associate_business_plan(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', plan_item_id='bpitem-5abcd3ef6gh7k', association_resource_identifier='arn:aws:partnercentral:us-east-1:123456789012:catalog/AWS/opportunity/O1234567890')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.associate_business_plan_request.AssociateBusinessPlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.associate_business_plan_response.AssociateBusinessPlanResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.associate_business_plan

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.associate_business_plan.async_associate_business_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateBusinessPlan")
        )
        input_: capo_partnercentral_account.types.associate_business_plan_request.AssociateBusinessPlanRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "plan_item_id": plan_item_id,
            "association_resource_identifier": association_resource_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_business_plan(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.cancel_business_plan_response.CancelBusinessPlanResponse":
        """<p>Cancels a business plan in <code>DRAFT</code>, <code>IN_REVIEW</code>, or <code>ACTIVE</code> status and returns the canceled plan. You can't undo this action. Canceling an <code>IN_REVIEW</code> plan also cancels its open submission task.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Cancel a business plan

            >>> await client.cancel_business_plan(catalog='AWS', identifier='bp-3jwr6tbe5pcly', client_token='cancel-bp-2026-emea-v1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.cancel_business_plan_request.CancelBusinessPlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.cancel_business_plan_response.CancelBusinessPlanResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.cancel_business_plan

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.cancel_business_plan.async_cancel_business_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.cancel_business_plan_response.CancelBusinessPlanResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.cancel_business_plan_response

            return capo_partnercentral_account.types.cancel_business_plan_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CancelBusinessPlan", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.cancel_business_plan_request.CancelBusinessPlanRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_business_plan_submission_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        task_id: "capo_partnercentral_account.types.business_plan_submission_task_id.BusinessPlanSubmissionTaskId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.cancel_business_plan_submission_task_response.CancelBusinessPlanSubmissionTaskResponse":
        """<p>Cancels the open submission task of a business plan, which withdraws the plan from review. The task status changes to <code>CANCELED</code>, and the plan returns from <code>IN_REVIEW</code> to <code>DRAFT</code> status. You can cancel only the plan's most recent submission task, and only while its status is <code>IN_PROGRESS</code>.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>
            task_id (str): <p>The ID of the submission task to cancel. It must be the plan's most recent submission task, and its status must be <code>IN_PROGRESS</code>.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Cancel a submission that is in review

            >>> await client.cancel_business_plan_submission_task(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', task_id='bptask-2a3b4c5d6e7fh', client_token='cancel-submit-bp-2026-v1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.cancel_business_plan_submission_task_request.CancelBusinessPlanSubmissionTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.cancel_business_plan_submission_task_response.CancelBusinessPlanSubmissionTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.cancel_business_plan_submission_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.cancel_business_plan_submission_task.async_cancel_business_plan_submission_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelBusinessPlanSubmissionTask")
        )
        input_: capo_partnercentral_account.types.cancel_business_plan_submission_task_request.CancelBusinessPlanSubmissionTaskRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "task_id": task_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_business_plan_item(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        type: "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType",
        name: "capo_partnercentral_account.types.business_plan_item_name.BusinessPlanItemName",
        detail: "capo_partnercentral_account.types.business_plan_item_detail.BusinessPlanItemDetail",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        status: Optional[
            "capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus"
        ] = None,
        owner: Optional[
            "capo_partnercentral_account.types.business_plan_item_owner.BusinessPlanItemOwner"
        ] = None,
        location: Optional[
            "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
        ] = None,
        stage: Optional[
            "capo_partnercentral_account.types.business_plan_item_stage.BusinessPlanItemStage"
        ] = None,
        due_at: Optional["capo_partnercentral_account.types.date_time.DateTime"] = None,
        parent_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        contributes_to_item_ids: Optional[
            "capo_partnercentral_account.types.business_plan_item_id_list.BusinessPlanItemIdList"
        ] = None,
        keywords: Optional[
            "capo_partnercentral_account.types.business_plan_item_keyword_list.BusinessPlanItemKeywordList"
        ] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.create_business_plan_item_response.CreateBusinessPlanItemResponse":
        """<p>Creates an item in a business plan. An item is a goal, key performance indicator (KPI), initiative, or activity. The plan must be in <code>DRAFT</code> or <code>ACTIVE</code> status.</p> <p>The item's <code>Detail</code> must follow the plan's item schema. To get the schema, call <code>GetBusinessPlanItemSchema</code>. The <i>Items per business plan</i> quota limits how many items a plan can contain. For more information, see <a href="https://docs.aws.amazon.com/partner-central/latest/developer-guide/account-quotas.html">Quotas for the AWS Partner Central Account API</a>.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            type (capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType): <p>The type of the item. You can create items of the following types:</p> <ul> <li> <p> <code>GOAL</code> - A revenue objective for the plan year, with a target.</p> </li> <li> <p> <code>KPI</code> - A key performance indicator (KPI) that measures one of the predefined business plan metrics.</p> </li> <li> <p> <code>INITIATIVE</code> - A program that you run during the plan year.</p> </li> <li> <p> <code>ACTIVITY</code> - A task in an initiative.</p> </li> </ul> <p>You can't create <code>PARTNERSHIP_GOAL</code> or <code>STRATEGIC_GOAL</code> items.</p>
            name (str): <p>The name that you give the item. Required when you create or update an item of any type. When you update an item, the name that you provide replaces the current name.</p>
            status (capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus, optional): <p>The progress status of the item. If you don't provide a status when you create an item, the status is <code>NOT_STARTED</code>. You can use the following statuses:</p> <ul> <li> <p> <code>NOT_STARTED</code> - Work on the item hasn't started.</p> </li> <li> <p> <code>ON_TRACK</code> - The item is on track.</p> </li> <li> <p> <code>AT_RISK</code> - The item is at risk.</p> </li> <li> <p> <code>DROPPED</code> - You stopped working on the item. You can change the status again later.</p> </li> <li> <p> <code>COMPLETED</code> - The item is complete.</p> </li> <li> <p> <code>MISSED</code> - The item didn't meet its target. Applies only to <code>GOAL</code>, <code>KPI</code>, <code>PARTNERSHIP_GOAL</code>, and <code>STRATEGIC_GOAL</code> items.</p> </li> <li> <p> <code>NOT_COMPLETE</code> - The item wasn't completed. Applies only to <code>INITIATIVE</code> and <code>ACTIVITY</code> items.</p> </li> </ul>
            owner (str, optional): <p>The person in your organization who owns the item. If you don't provide an owner when you create an item, the item has no owner. When you update an item, the owner doesn't change if you don't provide one.</p>
            location (capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation, optional): <p>The location of the item. Locations have four levels: <code>GLOBAL</code>, a geographic region such as <code>NORTH_AMERICA</code>, a sub-region such as <code>CANADA_SUB_REGION</code>, and a country, as an ISO 3166-1 alpha-2 code such as <code>CA</code>. Each level contains the levels below it. The item's location must be the same as, or within, the location of the plan and of the item's parent initiative. For example, in a plan whose location is <code>NORTH_AMERICA</code>, an item can use <code>NORTH_AMERICA</code>, <code>CANADA_SUB_REGION</code>, or <code>CA</code>, but not <code>GLOBAL</code> or <code>EUROPE_NORTH</code>. If you don't provide a location when you create an item, the item has the plan's location.</p>
            stage (capo_partnercentral_account.types.business_plan_item_stage.BusinessPlanItemStage, optional): <p>The stage that the item belongs to: <code>BUILD</code>, <code>MARKET</code>, <code>SELL</code>, or <code>ONBOARD</code>. If an activity's stage is <code>MARKET</code>, its <code>Detail</code> must follow the <code>MARKETING_ACTIVITY</code> entry of the plan's item schema.</p>
            due_at (datetime.datetime, optional): <p>The date and time when the item is due, in ISO 8601 format (UTC). Applies only to initiatives and activities. After you set a due date, you can change it but not remove it.</p>
            parent_item_id (str, optional): <p>The ID of the initiative that contains the activity. The initiative must be in the same plan. Required for activities and not allowed for other item types.</p>
            contributes_to_item_ids (list[str], optional): <p>The IDs of the goals and key performance indicators (KPIs) in the same plan that the item contributes to. Applies only to initiatives and activities. You can list up to 10 goals and 10 KPIs.</p> <p>When you update an item, the list that you provide replaces the current list, and an empty list removes all contribution links. If you send two updates to the same item at the same time, the update that AWS Partner Central processes last takes effect.</p>
            keywords (list[str], optional): <p>Keywords for the item, up to 20. When you update an item, the list that you provide replaces the current list, and an empty list removes all keywords.</p>
            detail (object): <p>The content of the item, as a JSON document that follows the plan's item schema. Its structure depends on the item's <code>Type</code> and, for an activity, its <code>Stage</code>. To get the schema, call <code>GetBusinessPlanItemSchema</code>.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a marketing activity under an initiative

            >>> await client.create_business_plan_item(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', client_token='create-item-2026-anycompany-activity-1', type='ACTIVITY', name='NAMER co-sell launch webinar', status='NOT_STARTED', owner='Partner Marketing Manager', location='US', stage='MARKET', due_at='2026-11-30T00:00:00.000Z', parent_item_id='bpitem-4ac2bhd3ef5gq', contributes_to_item_ids=['bpitem-5abcd3ef6gh7k', 'bpitem-3fgk7mn2pq4rs'], keywords=['co-sell', 'namer'], detail={'Name': 'NAMER co-sell launch webinar', 'Description': 'Run a joint webinar with the NAMER field team.', 'StartedAt': '2026-11-02T00:00:00Z', 'EventName': 'AWS Summit NAMER', 'ActivityType': 'WEBINAR_VIRTUAL_EVENT'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.create_business_plan_item_request.CreateBusinessPlanItemRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.create_business_plan_item_response.CreateBusinessPlanItemResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.create_business_plan_item

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.create_business_plan_item.async_create_business_plan_item(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.create_business_plan_item_request.CreateBusinessPlanItemRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.create_business_plan_item_request

            return capo_partnercentral_account.types.create_business_plan_item_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_account.types.create_business_plan_item_response.CreateBusinessPlanItemResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.create_business_plan_item_response

            return capo_partnercentral_account.types.create_business_plan_item_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateBusinessPlanItem",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_account.types.create_business_plan_item_request.CreateBusinessPlanItemRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "type": type,
            "name": name,
            "detail": detail,
        }
        if status is not None:
            input_["status"] = status
        if owner is not None:
            input_["owner"] = owner
        if location is not None:
            input_["location"] = location
        if stage is not None:
            input_["stage"] = stage
        if due_at is not None:
            input_["due_at"] = due_at
        if parent_item_id is not None:
            input_["parent_item_id"] = parent_item_id
        if contributes_to_item_ids is not None:
            input_["contributes_to_item_ids"] = contributes_to_item_ids
        if keywords is not None:
            input_["keywords"] = keywords
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_business_plan_attachment(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        file_name: "capo_partnercentral_account.types.file_name.FileName",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.delete_business_plan_attachment_response.DeleteBusinessPlanAttachmentResponse":
        """<p>Deletes an attachment from a business plan and returns the details of the deleted attachment. The plan must be in <code>DRAFT</code> or <code>ACTIVE</code> status. You can't delete an attachment while an attachment import task for it is in progress.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            file_name (str): <p>The file name of the attachment to delete. To find it, call <code>ListBusinessPlanAttachments</code> or <code>GetBusinessPlanAttachmentImportTask</code>.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an attachment

            >>> await client.delete_business_plan_attachment(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', file_name='q3-evidence.pdf', client_token='delete-q3-evidence-v1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.delete_business_plan_attachment_request.DeleteBusinessPlanAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.delete_business_plan_attachment_response.DeleteBusinessPlanAttachmentResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.delete_business_plan_attachment

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.delete_business_plan_attachment.async_delete_business_plan_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBusinessPlanAttachment")
        )
        input_: capo_partnercentral_account.types.delete_business_plan_attachment_request.DeleteBusinessPlanAttachmentRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "file_name": file_name,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_business_plan_item(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        plan_item_id: "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.delete_business_plan_item_response.DeleteBusinessPlanItemResponse":
        """<p>Permanently deletes an item from a business plan. The plan must be in <code>DRAFT</code> status.</p> <p>Before you delete an item, remove its child activities, contribution links, and associations.</p> <p>To stop working on an item without deleting it, call <code>UpdateBusinessPlanItem</code> and set its <code>Status</code> to <code>DROPPED</code>.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            plan_item_id (str): <p>The ID of the item to delete.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an item that has no links

            >>> await client.delete_business_plan_item(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', plan_item_id='bpitem-2wnhs5ktvy3ma')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.delete_business_plan_item_request.DeleteBusinessPlanItemRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.delete_business_plan_item_response.DeleteBusinessPlanItemResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.delete_business_plan_item

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.delete_business_plan_item.async_delete_business_plan_item(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBusinessPlanItem")
        )
        input_: capo_partnercentral_account.types.delete_business_plan_item_request.DeleteBusinessPlanItemRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "plan_item_id": plan_item_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_business_plan(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        plan_item_id: "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId",
        association_resource_identifier: "capo_partnercentral_account.types.association_resource_identifier.AssociationResourceIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.disassociate_business_plan_response.DisassociateBusinessPlanResponse":
        """<p>Removes the link between an item in a business plan and an opportunity or a campaign. If the link doesn't exist, the request succeeds without changing anything.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            plan_item_id (str): <p>The ID of the business plan item to unlink.</p>
            association_resource_identifier (str): <p>The Amazon Resource Name (ARN) of the opportunity or campaign to unlink from the item.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Remove an opportunity association from a business plan item

            >>> await client.disassociate_business_plan(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', plan_item_id='bpitem-5abcd3ef6gh7k', association_resource_identifier='arn:aws:partnercentral:us-east-1:123456789012:catalog/AWS/opportunity/O1234567890')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.disassociate_business_plan_request.DisassociateBusinessPlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.disassociate_business_plan_response.DisassociateBusinessPlanResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.disassociate_business_plan

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.disassociate_business_plan.async_disassociate_business_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateBusinessPlan")
        )
        input_: capo_partnercentral_account.types.disassociate_business_plan_request.DisassociateBusinessPlanRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "plan_item_id": plan_item_id,
            "association_resource_identifier": association_resource_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_business_plan_attachment(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        file_name: "capo_partnercentral_account.types.file_name.FileName",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_business_plan_attachment_response.GetBusinessPlanAttachmentResponse":
        """<p>Returns the details of an attachment in a business plan and a presigned URL that you can use to download the file. You can get an attachment only after its attachment import task succeeds.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            file_name (str): <p>The file name of the attachment. To find it, call <code>ListBusinessPlanAttachments</code> or <code>GetBusinessPlanAttachmentImportTask</code>.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an attachment and its download URL

            >>> await client.get_business_plan_attachment(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', file_name='q3-evidence.pdf')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_business_plan_attachment_request.GetBusinessPlanAttachmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_business_plan_attachment_response.GetBusinessPlanAttachmentResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_business_plan_attachment

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_business_plan_attachment.async_get_business_plan_attachment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.get_business_plan_attachment_response.GetBusinessPlanAttachmentResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.get_business_plan_attachment_response

            return capo_partnercentral_account.types.get_business_plan_attachment_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetBusinessPlanAttachment", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.get_business_plan_attachment_request.GetBusinessPlanAttachmentRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "file_name": file_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_business_plan_attachment_import_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        task_id: "capo_partnercentral_account.types.business_plan_attachment_import_task_id.BusinessPlanAttachmentImportTaskId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_business_plan_attachment_import_task_response.GetBusinessPlanAttachmentImportTaskResponse":
        """<p>Returns the details of an attachment import task. If the task status is <code>FAILED</code>, <code>ErrorDetailList</code> describes why the file wasn't attached.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            task_id (str): <p>The ID of the attachment import task. The task must belong to the plan in <code>PlanIdentifier</code>.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an attachment import task

            >>> await client.get_business_plan_attachment_import_task(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', task_id='bptask-3kr7mq6xz2abc')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_business_plan_attachment_import_task_request.GetBusinessPlanAttachmentImportTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_business_plan_attachment_import_task_response.GetBusinessPlanAttachmentImportTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_business_plan_attachment_import_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_business_plan_attachment_import_task.async_get_business_plan_attachment_import_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBusinessPlanAttachmentImportTask")
        )
        input_: capo_partnercentral_account.types.get_business_plan_attachment_import_task_request.GetBusinessPlanAttachmentImportTaskRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "task_id": task_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_business_plan_item(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        plan_item_id: "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_business_plan_item_response.GetBusinessPlanItemResponse":
        """<p>Returns the details of an item in a business plan, including its <code>Detail</code>. You can get the items of a plan in any status.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            plan_item_id (str): <p>The ID of the item.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an initiative

            >>> await client.get_business_plan_item(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', plan_item_id='bpitem-4ac2bhd3ef5gq')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_business_plan_item_request.GetBusinessPlanItemRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_business_plan_item_response.GetBusinessPlanItemResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_business_plan_item

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_business_plan_item.async_get_business_plan_item(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.get_business_plan_item_response.GetBusinessPlanItemResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.get_business_plan_item_response

            return capo_partnercentral_account.types.get_business_plan_item_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetBusinessPlanItem", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.get_business_plan_item_request.GetBusinessPlanItemRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "plan_item_id": plan_item_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_business_plan_item_schema(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_business_plan_item_schema_response.GetBusinessPlanItemSchemaResponse":
        """<p>Returns the JSON Schema (draft-07) that the items of a business plan must follow. Use the schema to build the <code>Detail</code> of each item. A plan keeps the schema that it was created with.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get the item schema a business plan is bound to

            >>> await client.get_business_plan_item_schema(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_business_plan_item_schema_request.GetBusinessPlanItemSchemaRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_business_plan_item_schema_response.GetBusinessPlanItemSchemaResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_business_plan_item_schema

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_business_plan_item_schema.async_get_business_plan_item_schema(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBusinessPlanItemSchema")
        )
        input_: capo_partnercentral_account.types.get_business_plan_item_schema_request.GetBusinessPlanItemSchemaRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_business_plan_submission_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        task_id: "capo_partnercentral_account.types.business_plan_submission_task_id.BusinessPlanSubmissionTaskId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_business_plan_submission_task_response.GetBusinessPlanSubmissionTaskResponse":
        """<p>Returns the details of a submission task. When AWS approves the plan, the task status is <code>SUCCEEDED</code> and the plan status is <code>ACTIVE</code>. When AWS asks for changes, the task status is <code>FAILED</code>, <code>ErrorDetailList</code> contains the reason <code>REWORK_NEEDED</code>, and the plan returns to <code>DRAFT</code> status.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            task_id (str): <p>The ID of the submission task. The task must belong to the plan in <code>PlanIdentifier</code>.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a submission task that AWS sent back for rework

            >>> await client.get_business_plan_submission_task(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', task_id='bptask-7a6b5c4d3e2fg')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_business_plan_submission_task_request.GetBusinessPlanSubmissionTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_business_plan_submission_task_response.GetBusinessPlanSubmissionTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_business_plan_submission_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_business_plan_submission_task.async_get_business_plan_submission_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBusinessPlanSubmissionTask")
        )
        input_: capo_partnercentral_account.types.get_business_plan_submission_task_request.GetBusinessPlanSubmissionTaskRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "task_id": task_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_business_plan_attachment_import_tasks(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.list_business_plan_attachment_import_tasks_response.ListBusinessPlanAttachmentImportTasksResponse":
        """<p>Lists the attachment import tasks of a business plan, newest first. If the response includes <code>NextToken</code>, call the operation again with that token to get the next page.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of results to return in one page. The default is 25.</p>
            next_token (str, optional): <p>The token for the next page of results, from a previous response.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the attachment import tasks of a business plan

            >>> await client.list_business_plan_attachment_import_tasks(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', max_results=25)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_business_plan_attachment_import_tasks_request.ListBusinessPlanAttachmentImportTasksRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_business_plan_attachment_import_tasks_response.ListBusinessPlanAttachmentImportTasksResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_business_plan_attachment_import_tasks

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_business_plan_attachment_import_tasks.async_list_business_plan_attachment_import_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBusinessPlanAttachmentImportTasks")
        )
        input_: capo_partnercentral_account.types.list_business_plan_attachment_import_tasks_request.ListBusinessPlanAttachmentImportTasksRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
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

    async def iter_list_business_plan_attachment_import_tasks(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.business_plan_attachment_import_task.BusinessPlanAttachmentImportTask]":
        _token = next_token
        while True:
            _response = await self.list_business_plan_attachment_import_tasks(
                config_overrides=config_overrides,
                catalog=catalog,
                plan_identifier=plan_identifier,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("tasks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_business_plan_attachments(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        plan_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.list_business_plan_attachments_response.ListBusinessPlanAttachmentsResponse":
        """<p>Lists the attachments of a business plan in file name order. The list includes only attachments whose import task succeeded.</p> <p>A page can contain fewer results than <code>MaxResults</code>, or none, while more results remain. If the response includes <code>NextToken</code>, call the operation again with that token to get the next page. To download a file, call <code>GetBusinessPlanAttachment</code>.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            plan_item_id (str, optional): <p>The ID of a business plan item, to list only the attachments that relate to it.</p>
            max_results (int, optional): <p>The maximum number of results to return in one page. The default is 25. If you specify a value greater than 50, a page contains at most 50 attachments.</p>
            next_token (str, optional): <p>The token for the next page of results, from a previous response.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the attachments of a business plan

            >>> await client.list_business_plan_attachments(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_business_plan_attachments_request.ListBusinessPlanAttachmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_business_plan_attachments_response.ListBusinessPlanAttachmentsResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_business_plan_attachments

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_business_plan_attachments.async_list_business_plan_attachments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBusinessPlanAttachments")
        )
        input_: capo_partnercentral_account.types.list_business_plan_attachments_request.ListBusinessPlanAttachmentsRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
        }
        if plan_item_id is not None:
            input_["plan_item_id"] = plan_item_id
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

    async def iter_list_business_plan_attachments(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        plan_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.attachment_summary.AttachmentSummary]":
        _token = next_token
        while True:
            _response = await self.list_business_plan_attachments(
                config_overrides=config_overrides,
                catalog=catalog,
                plan_identifier=plan_identifier,
                plan_item_id=plan_item_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("attachment_summary_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_business_plan_history(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        scope: Optional[
            "capo_partnercentral_account.types.business_plan_history_scope.BusinessPlanHistoryScope"
        ] = None,
        plan_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        type: Optional[
            "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
        ] = None,
    ) -> "capo_partnercentral_account.types.list_business_plan_history_response.ListBusinessPlanHistoryResponse":
        """<p>Lists the change history of a business plan and its items, newest first. Each entry lists the attributes that one change modified, and whether you or AWS made the change. If the response includes <code>NextToken</code>, call the operation again with that token to get the next page.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of results to return in one page. The default is 25.</p>
            next_token (str, optional): <p>The token for the next page of results, from a previous response.</p>
            scope (capo_partnercentral_account.types.business_plan_history_scope.BusinessPlanHistoryScope, optional): <p>Lists only changes to the plan (<code>PLAN</code>) or only changes to its items (<code>ITEM</code>). You can't use <code>PLAN</code> with <code>PlanItemId</code> or <code>Type</code>.</p>
            plan_item_id (str, optional): <p>The ID of an item, to list only the changes to that item. The history of a deleted item remains available.</p>
            type (capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType, optional): <p>An item type, to list only the changes to items of that type.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the plan-level change history of a business plan

            >>> await client.list_business_plan_history(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', scope='PLAN', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_business_plan_history_request.ListBusinessPlanHistoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_business_plan_history_response.ListBusinessPlanHistoryResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_business_plan_history

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_business_plan_history.async_list_business_plan_history(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.list_business_plan_history_response.ListBusinessPlanHistoryResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.list_business_plan_history_response

            return capo_partnercentral_account.types.list_business_plan_history_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListBusinessPlanHistory", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.list_business_plan_history_request.ListBusinessPlanHistoryRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if scope is not None:
            input_["scope"] = scope
        if plan_item_id is not None:
            input_["plan_item_id"] = plan_item_id
        if type is not None:
            input_["type"] = type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_business_plan_history(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        scope: Optional[
            "capo_partnercentral_account.types.business_plan_history_scope.BusinessPlanHistoryScope"
        ] = None,
        plan_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        type: Optional[
            "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.business_plan_history_entry.BusinessPlanHistoryEntry]":
        _token = next_token
        while True:
            _response = await self.list_business_plan_history(
                config_overrides=config_overrides,
                catalog=catalog,
                plan_identifier=plan_identifier,
                max_results=max_results,
                next_token=_token,
                scope=scope,
                plan_item_id=plan_item_id,
                type=type,
            )
            _page = _resolve_path(_response, ("entries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_business_plan_submission_tasks(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.list_business_plan_submission_tasks_response.ListBusinessPlanSubmissionTasksResponse":
        """<p>Lists the submission tasks of a business plan, newest first. The list includes every time that the plan was submitted for review. If the response includes <code>NextToken</code>, call the operation again with that token to get the next page.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of results to return in one page. The default is 25.</p>
            next_token (str, optional): <p>The token for the next page of results, from a previous response.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the submission tasks of a business plan

            >>> await client.list_business_plan_submission_tasks(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_business_plan_submission_tasks_request.ListBusinessPlanSubmissionTasksRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_business_plan_submission_tasks_response.ListBusinessPlanSubmissionTasksResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_business_plan_submission_tasks

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_business_plan_submission_tasks.async_list_business_plan_submission_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBusinessPlanSubmissionTasks")
        )
        input_: capo_partnercentral_account.types.list_business_plan_submission_tasks_request.ListBusinessPlanSubmissionTasksRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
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

    async def iter_list_business_plan_submission_tasks(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.business_plan_submission_task.BusinessPlanSubmissionTask]":
        _token = next_token
        while True:
            _response = await self.list_business_plan_submission_tasks(
                config_overrides=config_overrides,
                catalog=catalog,
                plan_identifier=plan_identifier,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("tasks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_business_plan_attachment_import_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        file_url: "capo_partnercentral_account.types.file_url.FileUrl",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        plan_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.start_business_plan_attachment_import_task_response.StartBusinessPlanAttachmentImportTaskResponse":
        """<p>Starts a task that attaches a file to a business plan. In <code>FileUrl</code>, provide an HTTPS URL for the file. The plan must be in <code>DRAFT</code> or <code>ACTIVE</code> status.</p> <p>The attachment's file name is the last segment of the URL path. If the plan already has an attachment with that name, the new file replaces it. To check whether the file was attached, call <code>GetBusinessPlanAttachmentImportTask</code>. The <i>Attachments per business plan</i> quota limits how many attachments a plan can contain, including imports in progress. For more information, see <a href="https://docs.aws.amazon.com/partner-central/latest/developer-guide/account-quotas.html">Quotas for the AWS Partner Central Account API</a>.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            file_url (str): <p>The HTTPS URL of the file to attach. AWS Partner Central must be able to download the file from this URL without credentials, for example from a presigned Amazon S3 URL. Responses don't include this value.</p> <p>The file must be a PDF, Word (.docx), Excel (.xlsx), PowerPoint (.pptx), PNG, JPEG, or CSV file, and it can be up to 25 MB. The file's content, not its extension, determines its type. The file name of the attachment is the last segment of the URL path.</p>
            plan_item_id (str, optional): <p>The ID of the business plan item that the attachment relates to. If you don't provide it, the attachment relates to the whole plan.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start importing a staged file as a business plan attachment

            >>> await client.start_business_plan_attachment_import_task(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', file_url='arn:aws:s3:::amzn-s3-demo-bucket/123456789012/q3-evidence.pdf?versionId=EXAMPLEK4x9', client_token='import-q3-evidence-v1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.start_business_plan_attachment_import_task_request.StartBusinessPlanAttachmentImportTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.start_business_plan_attachment_import_task_response.StartBusinessPlanAttachmentImportTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.start_business_plan_attachment_import_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.start_business_plan_attachment_import_task.async_start_business_plan_attachment_import_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.start_business_plan_attachment_import_task_request.StartBusinessPlanAttachmentImportTaskRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.start_business_plan_attachment_import_task_request

            return capo_partnercentral_account.types.start_business_plan_attachment_import_task_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "StartBusinessPlanAttachmentImportTask", redact_input=_redact_input
            ),
        )
        input_: capo_partnercentral_account.types.start_business_plan_attachment_import_task_request.StartBusinessPlanAttachmentImportTaskRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "file_url": file_url,
        }
        if plan_item_id is not None:
            input_["plan_item_id"] = plan_item_id
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_business_plan_submission_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.start_business_plan_submission_task_response.StartBusinessPlanSubmissionTaskResponse":
        """<p>Submits a business plan in <code>DRAFT</code> status for AWS review. The plan status changes to <code>IN_REVIEW</code>, and the task status is <code>IN_PROGRESS</code>. To get the result of the review, call <code>GetBusinessPlanSubmissionTask</code>.</p> <p>The plan must contain the content that its item schema requires. A plan can have only one open submission task. For more information, see <a href="https://docs.aws.amazon.com/partner-central/latest/developer-guide/working-with-business-plans-api.html">Working with business plans</a> in the <i>AWS Partner Central Developer Guide</i>.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Submit a business plan for AWS review

            >>> await client.start_business_plan_submission_task(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', client_token='submit-bp-2026-v2')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.start_business_plan_submission_task_request.StartBusinessPlanSubmissionTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.start_business_plan_submission_task_response.StartBusinessPlanSubmissionTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.start_business_plan_submission_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.start_business_plan_submission_task.async_start_business_plan_submission_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartBusinessPlanSubmissionTask")
        )
        input_: capo_partnercentral_account.types.start_business_plan_submission_task_request.StartBusinessPlanSubmissionTaskRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_business_plan_item(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        plan_identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier",
        name: "capo_partnercentral_account.types.business_plan_item_name.BusinessPlanItemName",
        plan_item_id: "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        type: Optional[
            "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
        ] = None,
        status: Optional[
            "capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus"
        ] = None,
        owner: Optional[
            "capo_partnercentral_account.types.business_plan_item_owner.BusinessPlanItemOwner"
        ] = None,
        location: Optional[
            "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
        ] = None,
        stage: Optional[
            "capo_partnercentral_account.types.business_plan_item_stage.BusinessPlanItemStage"
        ] = None,
        due_at: Optional["capo_partnercentral_account.types.date_time.DateTime"] = None,
        parent_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        contributes_to_item_ids: Optional[
            "capo_partnercentral_account.types.business_plan_item_id_list.BusinessPlanItemIdList"
        ] = None,
        keywords: Optional[
            "capo_partnercentral_account.types.business_plan_item_keyword_list.BusinessPlanItemKeywordList"
        ] = None,
        detail: Optional[
            "capo_partnercentral_account.types.business_plan_item_detail.BusinessPlanItemDetail"
        ] = None,
    ) -> "capo_partnercentral_account.types.update_business_plan_item_response.UpdateBusinessPlanItemResponse":
        """<p>Updates an item in a business plan and returns the updated item. Only the fields that you provide change. <code>ContributesToItemIds</code> and <code>Keywords</code> are exceptions: a list that you provide replaces the current list. The plan must be in <code>DRAFT</code> or <code>ACTIVE</code> status, and you can't change the item's <code>Type</code>.</p> <p>You must provide <code>Name</code> in every update, even one that changes only the <code>Status</code>. To stop working on an item without deleting it, set its <code>Status</code> to <code>DROPPED</code>.</p>

        Args:
            catalog (str): <p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            plan_identifier (str): <p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            type (capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType, optional): <p>The type of the item. You can create items of type <code>GOAL</code>, <code>KPI</code>, <code>INITIATIVE</code>, and <code>ACTIVITY</code>. <code>PARTNERSHIP_GOAL</code> and <code>STRATEGIC_GOAL</code> items come from business plans that AWS migrated to AWS Partner Central. You can't create items of these types. Required when you create an item. When you update an item, the value must match the item's current type.</p>
            name (str): <p>The name that you give the item. Required when you create or update an item of any type. When you update an item, the name that you provide replaces the current name.</p>
            status (capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus, optional): <p>The progress status of the item. If you don't provide a status when you create an item, the status is <code>NOT_STARTED</code>. You can use the following statuses:</p> <ul> <li> <p> <code>NOT_STARTED</code> - Work on the item hasn't started.</p> </li> <li> <p> <code>ON_TRACK</code> - The item is on track.</p> </li> <li> <p> <code>AT_RISK</code> - The item is at risk.</p> </li> <li> <p> <code>DROPPED</code> - You stopped working on the item. You can change the status again later.</p> </li> <li> <p> <code>COMPLETED</code> - The item is complete.</p> </li> <li> <p> <code>MISSED</code> - The item didn't meet its target. Applies only to <code>GOAL</code>, <code>KPI</code>, <code>PARTNERSHIP_GOAL</code>, and <code>STRATEGIC_GOAL</code> items.</p> </li> <li> <p> <code>NOT_COMPLETE</code> - The item wasn't completed. Applies only to <code>INITIATIVE</code> and <code>ACTIVITY</code> items.</p> </li> </ul>
            owner (str, optional): <p>The person in your organization who owns the item. If you don't provide an owner when you create an item, the item has no owner. When you update an item, the owner doesn't change if you don't provide one.</p>
            location (capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation, optional): <p>The location of the item. Locations have four levels: <code>GLOBAL</code>, a geographic region such as <code>NORTH_AMERICA</code>, a sub-region such as <code>CANADA_SUB_REGION</code>, and a country, as an ISO 3166-1 alpha-2 code such as <code>CA</code>. Each level contains the levels below it. The item's location must be the same as, or within, the location of the plan and of the item's parent initiative. For example, in a plan whose location is <code>NORTH_AMERICA</code>, an item can use <code>NORTH_AMERICA</code>, <code>CANADA_SUB_REGION</code>, or <code>CA</code>, but not <code>GLOBAL</code> or <code>EUROPE_NORTH</code>. If you don't provide a location when you create an item, the item has the plan's location.</p>
            stage (capo_partnercentral_account.types.business_plan_item_stage.BusinessPlanItemStage, optional): <p>The stage that the item belongs to: <code>BUILD</code>, <code>MARKET</code>, <code>SELL</code>, or <code>ONBOARD</code>. If an activity's stage is <code>MARKET</code>, its <code>Detail</code> must follow the <code>MARKETING_ACTIVITY</code> entry of the plan's item schema.</p>
            due_at (datetime.datetime, optional): <p>The date and time when the item is due, in ISO 8601 format (UTC). Applies only to initiatives and activities. After you set a due date, you can change it but not remove it.</p>
            parent_item_id (str, optional): <p>The ID of the initiative that contains the activity. The initiative must be in the same plan. Required for activities and not allowed for other item types.</p>
            contributes_to_item_ids (list[str], optional): <p>The IDs of the goals and key performance indicators (KPIs) in the same plan that the item contributes to. Applies only to initiatives and activities. You can list up to 10 goals and 10 KPIs.</p> <p>When you update an item, the list that you provide replaces the current list, and an empty list removes all contribution links. If you send two updates to the same item at the same time, the update that AWS Partner Central processes last takes effect.</p>
            keywords (list[str], optional): <p>Keywords for the item, up to 20. When you update an item, the list that you provide replaces the current list, and an empty list removes all keywords.</p>
            detail (object, optional): <p>The content of the item, as a JSON document that follows the plan's item schema. Its structure depends on the item's <code>Type</code> and, for an activity, its <code>Stage</code>. To get the schema, call <code>GetBusinessPlanItemSchema</code>. Required when you create an item.</p>
            plan_item_id (str): <p>The ID of the item to update.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update the status and detail of an activity

            >>> await client.update_business_plan_item(catalog='AWS', plan_identifier='bp-7fkq2mxd4hzna', plan_item_id='bpitem-6cudeq4fza7bk', name='NAMER co-sell launch webinar', status='ON_TRACK', detail={'Name': 'NAMER co-sell launch webinar', 'Description': 'Run a joint webinar with the NAMER and LATAM field teams.', 'StartedAt': '2026-11-02T00:00:00Z', 'EventName': 'AWS Summit NAMER', 'ActivityType': 'WEBINAR_VIRTUAL_EVENT'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.update_business_plan_item_request.UpdateBusinessPlanItemRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.update_business_plan_item_response.UpdateBusinessPlanItemResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.update_business_plan_item

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.update_business_plan_item.async_update_business_plan_item(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.update_business_plan_item_request.UpdateBusinessPlanItemRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.update_business_plan_item_request

            return capo_partnercentral_account.types.update_business_plan_item_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_account.types.update_business_plan_item_response.UpdateBusinessPlanItemResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.update_business_plan_item_response

            return capo_partnercentral_account.types.update_business_plan_item_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateBusinessPlanItem",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_account.types.update_business_plan_item_request.UpdateBusinessPlanItemRequest = {
            "catalog": catalog,
            "plan_identifier": plan_identifier,
            "name": name,
            "plan_item_id": plan_item_id,
        }
        if type is not None:
            input_["type"] = type
        if status is not None:
            input_["status"] = status
        if owner is not None:
            input_["owner"] = owner
        if location is not None:
            input_["location"] = location
        if stage is not None:
            input_["stage"] = stage
        if due_at is not None:
            input_["due_at"] = due_at
        if parent_item_id is not None:
            input_["parent_item_id"] = parent_item_id
        if contributes_to_item_ids is not None:
            input_["contributes_to_item_ids"] = contributes_to_item_ids
        if keywords is not None:
            input_["keywords"] = keywords
        if detail is not None:
            input_["detail"] = detail

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_business_plan_associations(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        plan_identifier: Optional[
            "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
        ] = None,
        association_resource_identifier: Optional[
            "capo_partnercentral_account.types.association_resource_identifier.AssociationResourceIdentifier"
        ] = None,
    ) -> "capo_partnercentral_account.types.list_business_plan_associations_response.ListBusinessPlanAssociationsResponse":
        """<p>Lists the associations between your business plan items and opportunities or campaigns, newest first. To narrow the results, filter by plan, by associated resource, or by both. Without filters, the operation lists the associations of all your plans in the catalog. If the response includes <code>NextToken</code>, call the operation again with that token to get the next page.</p>

        Args:
            catalog (str): <p>The catalog to list associations in. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of results to return in one page. The default is 25.</p>
            next_token (str, optional): <p>The token for the next page of results, from a previous response.</p>
            plan_identifier (str, optional): <p>The business plan, to list only that plan's associations. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            association_resource_identifier (str, optional): <p>The Amazon Resource Name (ARN) of an opportunity or campaign, to list only its associations.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the associations of a business plan

            >>> await client.list_business_plan_associations(catalog='AWS', max_results=10, plan_identifier='bp-7fkq2mxd4hzna')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_business_plan_associations_request.ListBusinessPlanAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_business_plan_associations_response.ListBusinessPlanAssociationsResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_business_plan_associations

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_business_plan_associations.async_list_business_plan_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBusinessPlanAssociations")
        )
        input_: capo_partnercentral_account.types.list_business_plan_associations_request.ListBusinessPlanAssociationsRequest = {
            "catalog": catalog
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if plan_identifier is not None:
            input_["plan_identifier"] = plan_identifier
        if association_resource_identifier is not None:
            input_["association_resource_identifier"] = association_resource_identifier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_business_plan_associations(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        plan_identifier: Optional[
            "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
        ] = None,
        association_resource_identifier: Optional[
            "capo_partnercentral_account.types.association_resource_identifier.AssociationResourceIdentifier"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.association_summary.AssociationSummary]":
        _token = next_token
        while True:
            _response = await self.list_business_plan_associations(
                config_overrides=config_overrides,
                catalog=catalog,
                max_results=max_results,
                next_token=_token,
                plan_identifier=plan_identifier,
                association_resource_identifier=association_resource_identifier,
            )
            _page = _resolve_path(_response, ("associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_business_plan_items(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        plan_identifier: Optional[
            "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
        ] = None,
        type: Optional[
            "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
        ] = None,
        status: Optional[
            "capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus"
        ] = None,
        location: Optional[
            "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
        ] = None,
        parent_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        contribution_by_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        contribution_to_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
    ) -> "capo_partnercentral_account.types.list_business_plan_items_response.ListBusinessPlanItemsResponse":
        """<p>Lists business plan items, most recently updated first. To list the items of one plan, provide <code>PlanIdentifier</code>. If you don't, the operation lists the items of all your plans in the catalog. If the response includes <code>NextToken</code>, call the operation again with that token to get the next page.</p> <p>The filters match item fields such as <code>Type</code> and <code>Status</code>, not the fields in an item's <code>Detail</code>. Use <code>ParentItemId</code> to list an initiative's activities, <code>ContributionByItemId</code> to list the goals and key performance indicators (KPIs) that an item contributes to, and <code>ContributionToItemId</code> to list the items that contribute to a goal or KPI.</p>

        Args:
            catalog (str): <p>The catalog to list items in. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>
            max_results (int, optional): <p>The maximum number of results to return in one page. The default is 25.</p>
            next_token (str, optional): <p>The token for the next page of results, from a previous response.</p>
            plan_identifier (str, optional): <p>The business plan, to list only that plan's items. If you don't provide it, the operation lists the items of all your plans in the catalog. Required when you use <code>ContributionByItemId</code> or <code>ContributionToItemId</code>. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>
            type (capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType, optional): <p>Lists only items of this type.</p>
            status (capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus, optional): <p>Lists only items with this status.</p>
            location (capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation, optional): <p>Lists only items with exactly this location. A geographic region such as <code>NORTH_AMERICA</code> doesn't match items whose location is a sub-region or country in that region.</p>
            parent_item_id (str, optional): <p>The ID of an initiative, to list its activities.</p>
            contribution_by_item_id (str, optional): <p>The ID of an initiative or activity, to list the goals and key performance indicators (KPIs) that it contributes to. The results list the most recent contribution link first. Requires <code>PlanIdentifier</code>. You can't use it with <code>ContributionToItemId</code>.</p>
            contribution_to_item_id (str, optional): <p>The ID of a goal or key performance indicator (KPI), to list the initiatives and activities that contribute to it. The results list the most recent contribution link first. Requires <code>PlanIdentifier</code>. You can't use it with <code>ContributionByItemId</code>.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the on-track items of a business plan

            >>> await client.list_business_plan_items(catalog='AWS', max_results=10, plan_identifier='bp-7fkq2mxd4hzna', status='ON_TRACK')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_business_plan_items_request.ListBusinessPlanItemsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_business_plan_items_response.ListBusinessPlanItemsResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_business_plan_items

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_business_plan_items.async_list_business_plan_items(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.list_business_plan_items_response.ListBusinessPlanItemsResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.list_business_plan_items_response

            return capo_partnercentral_account.types.list_business_plan_items_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListBusinessPlanItems", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.list_business_plan_items_request.ListBusinessPlanItemsRequest = {
            "catalog": catalog
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if plan_identifier is not None:
            input_["plan_identifier"] = plan_identifier
        if type is not None:
            input_["type"] = type
        if status is not None:
            input_["status"] = status
        if location is not None:
            input_["location"] = location
        if parent_item_id is not None:
            input_["parent_item_id"] = parent_item_id
        if contribution_by_item_id is not None:
            input_["contribution_by_item_id"] = contribution_by_item_id
        if contribution_to_item_id is not None:
            input_["contribution_to_item_id"] = contribution_to_item_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_business_plan_items(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        plan_identifier: Optional[
            "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
        ] = None,
        type: Optional[
            "capo_partnercentral_account.types.business_plan_item_type.BusinessPlanItemType"
        ] = None,
        status: Optional[
            "capo_partnercentral_account.types.business_plan_item_status.BusinessPlanItemStatus"
        ] = None,
        location: Optional[
            "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
        ] = None,
        parent_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        contribution_by_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
        contribution_to_item_id: Optional[
            "capo_partnercentral_account.types.business_plan_item_id.BusinessPlanItemId"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.business_plan_item_summary.BusinessPlanItemSummary]":
        _token = next_token
        while True:
            _response = await self.list_business_plan_items(
                config_overrides=config_overrides,
                catalog=catalog,
                max_results=max_results,
                next_token=_token,
                plan_identifier=plan_identifier,
                type=type,
                status=status,
                location=location,
                parent_item_id=parent_item_id,
                contribution_by_item_id=contribution_by_item_id,
                contribution_to_item_id=contribution_to_item_id,
            )
            _page = _resolve_path(_response, ("business_plan_item_summary_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_connection_invitation(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        connection_type: "capo_partnercentral_account.types.connection_type.ConnectionType",
        email: "capo_partnercentral_account.types.email.Email",
        message: "capo_partnercentral_account.types.unicode_string_including_new_line.UnicodeStringIncludingNewLine",
        name: "capo_partnercentral_account.types.sensitive_unicode_string.SensitiveUnicodeString",
        receiver_identifier: "capo_partnercentral_account.types.participant_identifier.ParticipantIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.create_connection_invitation_response.CreateConnectionInvitationResponse":
        """<p>Creates a new connection invitation to establish a partnership with another organization.</p>

        Args:
            catalog (str): <p>The catalog identifier where the connection invitation will be created.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            connection_type (capo_partnercentral_account.types.connection_type.ConnectionType): <p>The type of connection being requested (e.g., reseller, distributor, technology partner).</p>
            email (str): <p>The email address of the person to send the connection invitation to.</p>
            message (str): <p>A custom message to include with the connection invitation.</p>
            name (str): <p>The name of the person sending the connection invitation.</p>
            receiver_identifier (str): <p>The identifier of the organization or partner to invite for connection.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.create_connection_invitation_request.CreateConnectionInvitationRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.create_connection_invitation_response.CreateConnectionInvitationResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.create_connection_invitation

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.create_connection_invitation.async_create_connection_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.create_connection_invitation_request.CreateConnectionInvitationRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.create_connection_invitation_request

            return capo_partnercentral_account.types.create_connection_invitation_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_account.types.create_connection_invitation_response.CreateConnectionInvitationResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.create_connection_invitation_response

            return capo_partnercentral_account.types.create_connection_invitation_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateConnectionInvitation",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_account.types.create_connection_invitation_request.CreateConnectionInvitationRequest = {
            "catalog": catalog,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
            "connection_type": connection_type,
            "email": email,
            "message": message,
            "name": name,
            "receiver_identifier": receiver_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_connection_invitation(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.connection_invitation_id.ConnectionInvitationId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_connection_invitation_response.GetConnectionInvitationResponse":
        """<p>Retrieves detailed information about a specific connection invitation.</p>

        Args:
            catalog (str): <p>The catalog identifier where the connection invitation exists.</p>
            identifier (str): <p>The unique identifier of the connection invitation to retrieve.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_connection_invitation_request.GetConnectionInvitationRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_connection_invitation_response.GetConnectionInvitationResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_connection_invitation

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_connection_invitation.async_get_connection_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.get_connection_invitation_response.GetConnectionInvitationResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.get_connection_invitation_response

            return capo_partnercentral_account.types.get_connection_invitation_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetConnectionInvitation", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.get_connection_invitation_request.GetConnectionInvitationRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_connection_invitations(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        connection_type: Optional[
            "capo_partnercentral_account.types.connection_type.ConnectionType"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        other_participant_identifiers: Optional[
            "capo_partnercentral_account.types.participant_identifier_list.ParticipantIdentifierList"
        ] = None,
        participant_type: Optional[
            "capo_partnercentral_account.types.participant_type.ParticipantType"
        ] = None,
        status: Optional[
            "capo_partnercentral_account.types.invitation_status.InvitationStatus"
        ] = None,
    ) -> "capo_partnercentral_account.types.list_connection_invitations_response.ListConnectionInvitationsResponse":
        """<p>Lists connection invitations for the partner account, with optional filtering by status, type, and other criteria.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            next_token (str, optional): <p>The token for retrieving the next page of results in paginated responses.</p>
            connection_type (capo_partnercentral_account.types.connection_type.ConnectionType, optional): <p>Filter results by connection type (e.g., reseller, distributor, technology partner).</p>
            max_results (int, optional): <p>The maximum number of connection invitations to return in a single response.</p>
            other_participant_identifiers (list[str], optional): <p>Filter results by specific participant identifiers.</p>
            participant_type (capo_partnercentral_account.types.participant_type.ParticipantType, optional): <p>Filter results by participant type (inviter or invitee).</p>
            status (capo_partnercentral_account.types.invitation_status.InvitationStatus, optional): <p>Filter results by invitation status (pending, accepted, rejected, canceled, expired).</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_connection_invitations_request.ListConnectionInvitationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_connection_invitations_response.ListConnectionInvitationsResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_connection_invitations

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_connection_invitations.async_list_connection_invitations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListConnectionInvitations")
        )
        input_: capo_partnercentral_account.types.list_connection_invitations_request.ListConnectionInvitationsRequest = {
            "catalog": catalog
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if connection_type is not None:
            input_["connection_type"] = connection_type
        if max_results is not None:
            input_["max_results"] = max_results
        if other_participant_identifiers is not None:
            input_["other_participant_identifiers"] = other_participant_identifiers
        if participant_type is not None:
            input_["participant_type"] = participant_type
        if status is not None:
            input_["status"] = status

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_connection_invitations(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        connection_type: Optional[
            "capo_partnercentral_account.types.connection_type.ConnectionType"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        other_participant_identifiers: Optional[
            "capo_partnercentral_account.types.participant_identifier_list.ParticipantIdentifierList"
        ] = None,
        participant_type: Optional[
            "capo_partnercentral_account.types.participant_type.ParticipantType"
        ] = None,
        status: Optional[
            "capo_partnercentral_account.types.invitation_status.InvitationStatus"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.connection_invitation_summary.ConnectionInvitationSummary]":
        _token = next_token
        while True:
            _response = await self.list_connection_invitations(
                config_overrides=config_overrides,
                catalog=catalog,
                next_token=_token,
                connection_type=connection_type,
                max_results=max_results,
                other_participant_identifiers=other_participant_identifiers,
                participant_type=participant_type,
                status=status,
            )
            _page = _resolve_path(_response, ("connection_invitation_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def accept_connection_invitation(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.connection_invitation_id.ConnectionInvitationId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.accept_connection_invitation_response.AcceptConnectionInvitationResponse":
        """<p>Accepts a connection invitation from another partner, establishing a formal partnership connection between the two parties.</p>

        Args:
            catalog (str): <p>The catalog identifier where the connection invitation exists.</p>
            identifier (str): <p>The unique identifier of the connection invitation to accept.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.accept_connection_invitation_request.AcceptConnectionInvitationRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.accept_connection_invitation_response.AcceptConnectionInvitationResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.accept_connection_invitation

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.accept_connection_invitation.async_accept_connection_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.accept_connection_invitation_response.AcceptConnectionInvitationResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.accept_connection_invitation_response

            return capo_partnercentral_account.types.accept_connection_invitation_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "AcceptConnectionInvitation", redact_output=_redact_output
            ),
        )
        input_: capo_partnercentral_account.types.accept_connection_invitation_request.AcceptConnectionInvitationRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_connection_invitation(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.connection_invitation_id.ConnectionInvitationId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.cancel_connection_invitation_response.CancelConnectionInvitationResponse":
        """<p>Cancels a pending connection invitation before it has been accepted or rejected.</p>

        Args:
            catalog (str): <p>The catalog identifier where the connection invitation exists.</p>
            identifier (str): <p>The unique identifier of the connection invitation to cancel.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.cancel_connection_invitation_request.CancelConnectionInvitationRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.cancel_connection_invitation_response.CancelConnectionInvitationResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.cancel_connection_invitation

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.cancel_connection_invitation.async_cancel_connection_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.cancel_connection_invitation_response.CancelConnectionInvitationResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.cancel_connection_invitation_response

            return capo_partnercentral_account.types.cancel_connection_invitation_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CancelConnectionInvitation", redact_output=_redact_output
            ),
        )
        input_: capo_partnercentral_account.types.cancel_connection_invitation_request.CancelConnectionInvitationRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reject_connection_invitation(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.connection_invitation_id.ConnectionInvitationId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
        reason: Optional[str] = None,
    ) -> "capo_partnercentral_account.types.reject_connection_invitation_response.RejectConnectionInvitationResponse":
        """<p>Rejects a connection invitation from another partner, declining the partnership request.</p>

        Args:
            catalog (str): <p>The catalog identifier where the connection invitation exists.</p>
            identifier (str): <p>The unique identifier of the connection invitation to reject.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            reason (str, optional): <p>The reason for rejecting the connection invitation.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.reject_connection_invitation_request.RejectConnectionInvitationRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.reject_connection_invitation_response.RejectConnectionInvitationResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.reject_connection_invitation

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.reject_connection_invitation.async_reject_connection_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.reject_connection_invitation_response.RejectConnectionInvitationResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.reject_connection_invitation_response

            return capo_partnercentral_account.types.reject_connection_invitation_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "RejectConnectionInvitation", redact_output=_redact_output
            ),
        )
        input_: capo_partnercentral_account.types.reject_connection_invitation_request.RejectConnectionInvitationRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
        }
        if reason is not None:
            input_["reason"] = reason

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_connection_preferences(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_connection_preferences_response.GetConnectionPreferencesResponse":
        """<p>Retrieves the connection preferences for a partner account, including access settings and exclusions.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_connection_preferences_request.GetConnectionPreferencesRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_connection_preferences_response.GetConnectionPreferencesResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_connection_preferences

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_connection_preferences.async_get_connection_preferences(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetConnectionPreferences")
        )
        input_: capo_partnercentral_account.types.get_connection_preferences_request.GetConnectionPreferencesRequest = {
            "catalog": catalog
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_connection_preferences(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        revision: "capo_partnercentral_account.types.revision.Revision",
        access_type: "capo_partnercentral_account.types.access_type.AccessType",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        excluded_participant_identifiers: Optional[
            "capo_partnercentral_account.types.participant_identifier_list.ParticipantIdentifierList"
        ] = None,
    ) -> "capo_partnercentral_account.types.update_connection_preferences_response.UpdateConnectionPreferencesResponse":
        """<p>Updates the connection preferences for a partner account, modifying access settings and exclusions.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            revision (int): <p>The revision number of the connection preferences for optimistic locking.</p>
            access_type (capo_partnercentral_account.types.access_type.AccessType): <p>The access type setting for connections (e.g., open, restricted, invitation-only).</p>
            excluded_participant_identifiers (list[str], optional): <p>The updated list of participant identifiers to exclude from connections.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.update_connection_preferences_request.UpdateConnectionPreferencesRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.update_connection_preferences_response.UpdateConnectionPreferencesResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.update_connection_preferences

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.update_connection_preferences.async_update_connection_preferences(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateConnectionPreferences")
        )
        input_: capo_partnercentral_account.types.update_connection_preferences_request.UpdateConnectionPreferencesRequest = {
            "catalog": catalog,
            "revision": revision,
            "access_type": access_type,
        }
        if excluded_participant_identifiers is not None:
            input_["excluded_participant_identifiers"] = (
                excluded_participant_identifiers
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_connection(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.connection_id.ConnectionId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_connection_response.GetConnectionResponse":
        """<p>Retrieves detailed information about a specific connection between partners.</p>

        Args:
            catalog (str): <p>The catalog identifier where the connection exists.</p>
            identifier (str): <p>The unique identifier of the connection to retrieve.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_connection_request.GetConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_connection_response.GetConnectionResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_connection

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_connection.async_get_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.get_connection_response.GetConnectionResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.get_connection_response

            return capo_partnercentral_account.types.get_connection_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetConnection", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.get_connection_request.GetConnectionRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_connections(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        connection_type: Optional[
            "capo_partnercentral_account.types.connection_type_filter.ConnectionTypeFilter"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        other_participant_identifiers: Optional[
            "capo_partnercentral_account.types.participant_identifier_list.ParticipantIdentifierList"
        ] = None,
    ) -> "capo_partnercentral_account.types.list_connections_response.ListConnectionsResponse":
        """<p>Lists active connections for the partner account, with optional filtering by connection type and participant.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            next_token (str, optional): <p>The token for retrieving the next page of results in paginated responses.</p>
            connection_type (str, optional): <p>Filter results by connection type (e.g., reseller, distributor, technology partner).</p>
            max_results (int, optional): <p>The maximum number of connections to return in a single response.</p>
            other_participant_identifiers (list[str], optional): <p>Filter results by specific participant identifiers.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_connections_request.ListConnectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_connections_response.ListConnectionsResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_connections

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_connections.async_list_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListConnections")
        )
        input_: capo_partnercentral_account.types.list_connections_request.ListConnectionsRequest = {
            "catalog": catalog
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if connection_type is not None:
            input_["connection_type"] = connection_type
        if max_results is not None:
            input_["max_results"] = max_results
        if other_participant_identifiers is not None:
            input_["other_participant_identifiers"] = other_participant_identifiers

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_connections(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
        connection_type: Optional[
            "capo_partnercentral_account.types.connection_type_filter.ConnectionTypeFilter"
        ] = None,
        max_results: Optional[
            "capo_partnercentral_account.types.max_results.MaxResults"
        ] = None,
        other_participant_identifiers: Optional[
            "capo_partnercentral_account.types.participant_identifier_list.ParticipantIdentifierList"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.connection_summary.ConnectionSummary]":
        _token = next_token
        while True:
            _response = await self.list_connections(
                config_overrides=config_overrides,
                catalog=catalog,
                next_token=_token,
                connection_type=connection_type,
                max_results=max_results,
                other_participant_identifiers=other_participant_identifiers,
            )
            _page = _resolve_path(_response, ("connection_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def cancel_connection(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.connection_id.ConnectionId",
        connection_type: "capo_partnercentral_account.types.connection_type.ConnectionType",
        reason: str,
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.cancel_connection_response.CancelConnectionResponse":
        """<p>Cancels an existing connection between partners, terminating the partnership relationship.</p>

        Args:
            catalog (str): <p>The catalog identifier where the connection exists.</p>
            identifier (str): <p>The unique identifier of the connection to cancel.</p>
            connection_type (capo_partnercentral_account.types.connection_type.ConnectionType): <p>The type of connection to cancel (e.g., reseller, distributor, technology partner).</p>
            reason (str): <p>The reason for canceling the connection, providing context for the termination.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.cancel_connection_request.CancelConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.cancel_connection_response.CancelConnectionResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.cancel_connection

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.cancel_connection.async_cancel_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.cancel_connection_response.CancelConnectionResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.cancel_connection_response

            return capo_partnercentral_account.types.cancel_connection_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CancelConnection", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.cancel_connection_request.CancelConnectionRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "connection_type": connection_type,
            "reason": reason,
            "client_token": client_token
            if client_token is not None
            else str(uuid.uuid4()),
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_partner(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        legal_name: "capo_partnercentral_account.types.sensitive_unicode_string.SensitiveUnicodeString",
        primary_solution_type: "capo_partnercentral_account.types.primary_solution_type.PrimarySolutionType",
        alliance_lead_contact: "capo_partnercentral_account.types.alliance_lead_contact.AllianceLeadContact",
        email_verification_code: "capo_partnercentral_account.types.email_verification_code.EmailVerificationCode",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_partnercentral_account.types.tag_list.TagList"] = None,
    ) -> "capo_partnercentral_account.types.create_partner_response.CreatePartnerResponse":
        """<p>Creates a new partner account in the AWS Partner Network with the specified details and configuration.</p>

        Args:
            catalog (str): <p>The catalog identifier where the partner account will be created.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            legal_name (str): <p>The legal name of the organization becoming a partner.</p>
            primary_solution_type (capo_partnercentral_account.types.primary_solution_type.PrimarySolutionType): <p>The primary type of solution or service the partner provides (e.g., consulting, software, managed services).</p>
            alliance_lead_contact (capo_partnercentral_account.types.alliance_lead_contact.AllianceLeadContact): <p>The primary contact person for alliance and partnership matters.</p>
            email_verification_code (str): <p>The verification code sent to the alliance lead contact's email to confirm account creation.</p>
            tags (list[capo_partnercentral_account.types.tag.Tag], optional): <p>A list of tags to associate with the partner account for organization and billing purposes.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.create_partner_request.CreatePartnerRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.create_partner_response.CreatePartnerResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.create_partner

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.create_partner.async_create_partner(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.create_partner_request.CreatePartnerRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.create_partner_request

            return capo_partnercentral_account.types.create_partner_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_account.types.create_partner_response.CreatePartnerResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.create_partner_response

            return capo_partnercentral_account.types.create_partner_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreatePartner",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_account.types.create_partner_request.CreatePartnerRequest = {
            "catalog": catalog,
            "legal_name": legal_name,
            "primary_solution_type": primary_solution_type,
            "alliance_lead_contact": alliance_lead_contact,
            "email_verification_code": email_verification_code,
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

    async def get_partner(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_partner_response.GetPartnerResponse":
        """<p>Retrieves detailed information about a specific partner account.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account to retrieve.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_partner_request.GetPartnerRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_partner_response.GetPartnerResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_partner

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_partner.async_get_partner(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.get_partner_response.GetPartnerResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.get_partner_response

            return capo_partnercentral_account.types.get_partner_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetPartner", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.get_partner_request.GetPartnerRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_partners(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
    ) -> (
        "capo_partnercentral_account.types.list_partners_response.ListPartnersResponse"
    ):
        """<p>Lists partner accounts in the catalog, providing a summary view of all partners.</p>

        Args:
            catalog (str): <p>The catalog identifier to list partners from.</p>
            next_token (str, optional): <p>The token for retrieving the next page of results in paginated responses.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.list_partners_request.ListPartnersRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.list_partners_response.ListPartnersResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.list_partners

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.list_partners.async_list_partners(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.list_partners_response.ListPartnersResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.list_partners_response

            return capo_partnercentral_account.types.list_partners_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListPartners", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.list_partners_request.ListPartnersRequest = {
            "catalog": catalog
        }
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_partners(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        next_token: Optional[
            "capo_partnercentral_account.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_partnercentral_account.types.partner_summary.PartnerSummary]":
        _token = next_token
        while True:
            _response = await self.list_partners(
                config_overrides=config_overrides,
                catalog=catalog,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("partner_summary_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_aws_training_certification_email_domain(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        email: "capo_partnercentral_account.types.email.Email",
        email_verification_code: "capo_partnercentral_account.types.email_verification_code.EmailVerificationCode",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.associate_aws_training_certification_email_domain_response.AssociateAwsTrainingCertificationEmailDomainResponse":
        """<p>Associates an email domain with AWS training and certification for the partner account, enabling automatic verification of employee certifications.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            email (str): <p>The email address used to verify domain ownership for AWS training and certification association.</p>
            email_verification_code (str): <p>The verification code sent to the email address to confirm domain ownership.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.associate_aws_training_certification_email_domain_request.AssociateAwsTrainingCertificationEmailDomainRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.associate_aws_training_certification_email_domain_response.AssociateAwsTrainingCertificationEmailDomainResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.associate_aws_training_certification_email_domain

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.associate_aws_training_certification_email_domain.async_associate_aws_training_certification_email_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.associate_aws_training_certification_email_domain_request.AssociateAwsTrainingCertificationEmailDomainRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.associate_aws_training_certification_email_domain_request

            return capo_partnercentral_account.types.associate_aws_training_certification_email_domain_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "AssociateAwsTrainingCertificationEmailDomain",
                redact_input=_redact_input,
            ),
        )
        input_: capo_partnercentral_account.types.associate_aws_training_certification_email_domain_request.AssociateAwsTrainingCertificationEmailDomainRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "email": email,
            "email_verification_code": email_verification_code,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_profile_update_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        task_id: "capo_partnercentral_account.types.profile_task_id.ProfileTaskId",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.cancel_profile_update_task_response.CancelProfileUpdateTaskResponse":
        """<p>Cancels an in-progress profile update task, stopping any pending changes to the partner profile.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            task_id (str): <p>The unique identifier of the profile update task to cancel.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.cancel_profile_update_task_request.CancelProfileUpdateTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.cancel_profile_update_task_response.CancelProfileUpdateTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.cancel_profile_update_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.cancel_profile_update_task.async_cancel_profile_update_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelProfileUpdateTask")
        )
        input_: capo_partnercentral_account.types.cancel_profile_update_task_request.CancelProfileUpdateTaskRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "task_id": task_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_aws_training_certification_email_domain(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        domain_name: "capo_partnercentral_account.types.domain_name.DomainName",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.disassociate_aws_training_certification_email_domain_response.DisassociateAwsTrainingCertificationEmailDomainResponse":
        """<p>Removes the association between an email domain and AWS training and certification for the partner account.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            domain_name (str): <p>The domain name to disassociate from AWS training and certification.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.disassociate_aws_training_certification_email_domain_request.DisassociateAwsTrainingCertificationEmailDomainRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.disassociate_aws_training_certification_email_domain_response.DisassociateAwsTrainingCertificationEmailDomainResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.disassociate_aws_training_certification_email_domain

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.disassociate_aws_training_certification_email_domain.async_disassociate_aws_training_certification_email_domain(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DisassociateAwsTrainingCertificationEmailDomain"),
        )
        input_: capo_partnercentral_account.types.disassociate_aws_training_certification_email_domain_request.DisassociateAwsTrainingCertificationEmailDomainRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "domain_name": domain_name,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_alliance_lead_contact(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_alliance_lead_contact_response.GetAllianceLeadContactResponse":
        """<p>Retrieves the alliance lead contact information for a partner account.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_alliance_lead_contact_request.GetAllianceLeadContactRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_alliance_lead_contact_response.GetAllianceLeadContactResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_alliance_lead_contact

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_alliance_lead_contact.async_get_alliance_lead_contact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_partnercentral_account.types.get_alliance_lead_contact_response.GetAllianceLeadContactResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.get_alliance_lead_contact_response

            return capo_partnercentral_account.types.get_alliance_lead_contact_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAllianceLeadContact", redact_output=_redact_output),
        )
        input_: capo_partnercentral_account.types.get_alliance_lead_contact_request.GetAllianceLeadContactRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_profile_update_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_profile_update_task_response.GetProfileUpdateTaskResponse":
        """<p>Retrieves information about a specific profile update task.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_profile_update_task_request.GetProfileUpdateTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_profile_update_task_response.GetProfileUpdateTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_profile_update_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_profile_update_task.async_get_profile_update_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProfileUpdateTask")
        )
        input_: capo_partnercentral_account.types.get_profile_update_task_request.GetProfileUpdateTaskRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_profile_visibility(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_profile_visibility_response.GetProfileVisibilityResponse":
        """<p>Retrieves the visibility settings for a partner profile, determining who can see the profile information.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_profile_visibility_request.GetProfileVisibilityRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_profile_visibility_response.GetProfileVisibilityResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_profile_visibility

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_profile_visibility.async_get_profile_visibility(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProfileVisibility")
        )
        input_: capo_partnercentral_account.types.get_profile_visibility_request.GetProfileVisibilityRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_qualifications_association_details(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_qualifications_association_details_response.GetQualificationsAssociationDetailsResponse":
        """<p>Returns your current qualifications association status, the primary partner, and the full list of partners associated under the primary partner.</p>

        Args:
            catalog (str): <p>The catalog in which to look up the qualifications association. Valid values: <code>AWS</code>, <code>Sandbox</code>.</p>
            identifier (str): <p>Your partner identifier. You can provide either a partner ID (for example, <code>partner-abc123</code>) or a partner ARN. You must own this identifier.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_qualifications_association_details_request.GetQualificationsAssociationDetailsRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_qualifications_association_details_response.GetQualificationsAssociationDetailsResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_qualifications_association_details

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_qualifications_association_details.async_get_qualifications_association_details(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetQualificationsAssociationDetails")
        )
        input_: capo_partnercentral_account.types.get_qualifications_association_details_request.GetQualificationsAssociationDetailsRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_qualifications_association_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_qualifications_association_task_response.GetQualificationsAssociationTaskResponse":
        """<p>Retrieves the status and details of the most recent qualifications association task for your partner account. Use this operation to poll the progress of an association task initiated by <code>StartQualificationsAssociationTask</code>.</p>

        Args:
            catalog (str): <p>The catalog in which to look up the qualifications association task. Valid values: <code>AWS</code>, <code>Sandbox</code>.</p>
            identifier (str): <p>Your partner identifier. You can provide either a partner ID (for example, <code>partner-abc123</code>) or a partner ARN. You must own this identifier.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_qualifications_association_task_request.GetQualificationsAssociationTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_qualifications_association_task_response.GetQualificationsAssociationTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_qualifications_association_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_qualifications_association_task.async_get_qualifications_association_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetQualificationsAssociationTask")
        )
        input_: capo_partnercentral_account.types.get_qualifications_association_task_request.GetQualificationsAssociationTaskRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_qualifications_disassociation_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.get_qualifications_disassociation_task_response.GetQualificationsDisassociationTaskResponse":
        """<p>Retrieves the status and details of the most recent qualifications disassociation task for your partner account. Use this operation to poll the progress of a disassociation task initiated by <code>StartQualificationsDisassociationTask</code>.</p>

        Args:
            catalog (str): <p>The catalog in which to look up the qualifications disassociation task. Valid values: <code>AWS</code>, <code>Sandbox</code>.</p>
            identifier (str): <p>Your partner identifier. You can provide either a partner ID (for example, <code>partner-abc123</code>) or a partner ARN. You must own this identifier.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.get_qualifications_disassociation_task_request.GetQualificationsDisassociationTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.get_qualifications_disassociation_task_response.GetQualificationsDisassociationTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.get_qualifications_disassociation_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.get_qualifications_disassociation_task.async_get_qualifications_disassociation_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetQualificationsDisassociationTask")
        )
        input_: capo_partnercentral_account.types.get_qualifications_disassociation_task_request.GetQualificationsDisassociationTaskRequest = {
            "catalog": catalog,
            "identifier": identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_alliance_lead_contact(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        alliance_lead_contact: "capo_partnercentral_account.types.alliance_lead_contact.AllianceLeadContact",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        email_verification_code: Optional[
            "capo_partnercentral_account.types.email_verification_code.EmailVerificationCode"
        ] = None,
    ) -> "capo_partnercentral_account.types.put_alliance_lead_contact_response.PutAllianceLeadContactResponse":
        """<p>Creates or updates the alliance lead contact information for a partner account.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account.</p>
            alliance_lead_contact (capo_partnercentral_account.types.alliance_lead_contact.AllianceLeadContact): <p>The alliance lead contact information to set for the partner account.</p>
            email_verification_code (str, optional): <p>The verification code sent to the alliance lead contact's email to confirm the update.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.put_alliance_lead_contact_request.PutAllianceLeadContactRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.put_alliance_lead_contact_response.PutAllianceLeadContactResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.put_alliance_lead_contact

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.put_alliance_lead_contact.async_put_alliance_lead_contact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_partnercentral_account.types.put_alliance_lead_contact_request.PutAllianceLeadContactRequest",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.put_alliance_lead_contact_request

            return capo_partnercentral_account.types.put_alliance_lead_contact_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_partnercentral_account.types.put_alliance_lead_contact_response.PutAllianceLeadContactResponse",
        ) -> dict[str, Any]:
            import capo_partnercentral_account.types.put_alliance_lead_contact_response

            return capo_partnercentral_account.types.put_alliance_lead_contact_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "PutAllianceLeadContact",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_partnercentral_account.types.put_alliance_lead_contact_request.PutAllianceLeadContactRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "alliance_lead_contact": alliance_lead_contact,
        }
        if email_verification_code is not None:
            input_["email_verification_code"] = email_verification_code

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_profile_visibility(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        visibility: "capo_partnercentral_account.types.profile_visibility.ProfileVisibility",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
    ) -> "capo_partnercentral_account.types.put_profile_visibility_response.PutProfileVisibilityResponse":
        """<p>Sets the visibility level for a partner profile, controlling who can view the profile information.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account.</p>
            visibility (capo_partnercentral_account.types.profile_visibility.ProfileVisibility): <p>The visibility setting to apply to the partner profile.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.put_profile_visibility_request.PutProfileVisibilityRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.put_profile_visibility_response.PutProfileVisibilityResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.put_profile_visibility

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.put_profile_visibility.async_put_profile_visibility(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutProfileVisibility")
        )
        input_: capo_partnercentral_account.types.put_profile_visibility_request.PutProfileVisibilityRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "visibility": visibility,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_profile_update_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        task_details: "capo_partnercentral_account.types.task_details.TaskDetails",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.start_profile_update_task_response.StartProfileUpdateTaskResponse":
        """<p>Initiates a profile update task to modify partner profile information asynchronously.</p>

        Args:
            catalog (str): <p>The catalog identifier for the partner account.</p>
            identifier (str): <p>The unique identifier of the partner account.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            task_details (capo_partnercentral_account.types.task_details.TaskDetails): <p>The details of the profile updates to be performed.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request was rejected because it would exceed a service quota or limit. This may occur when trying to create more resources than allowed by the service limits.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.start_profile_update_task_request.StartProfileUpdateTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.start_profile_update_task_response.StartProfileUpdateTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.start_profile_update_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.start_profile_update_task.async_start_profile_update_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartProfileUpdateTask")
        )
        input_: capo_partnercentral_account.types.start_profile_update_task_request.StartProfileUpdateTaskRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "task_details": task_details,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_qualifications_association_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        primary_partner: "capo_partnercentral_account.types.qualifications_association_partner.QualificationsAssociationPartner",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.start_qualifications_association_task_response.StartQualificationsAssociationTaskResponse":
        """<p>Initiates an asynchronous task to associate your partner qualifications with a primary account. You must be a subsidiary of the primary account with an active subsidiary connection. Use <code>GetQualificationsAssociationTask</code> to monitor task progress.</p>

        Args:
            catalog (str): <p>The catalog in which to perform the qualifications association. Valid values: <code>AWS</code>, <code>Sandbox</code>.</p>
            identifier (str): <p>Your partner identifier. You can provide either a partner ID (for example, <code>partner-abc123</code>) or a partner ARN. You must own this identifier.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            primary_partner (capo_partnercentral_account.types.qualifications_association_partner.QualificationsAssociationPartner): <p>The primary (acquiring) partner's profile and account identifier to associate qualifications with. You must provide at least one of <code>ProfileId</code> or <code>AccountId</code>. You cannot specify yourself as the primary partner.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.start_qualifications_association_task_request.StartQualificationsAssociationTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.start_qualifications_association_task_response.StartQualificationsAssociationTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.start_qualifications_association_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.start_qualifications_association_task.async_start_qualifications_association_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartQualificationsAssociationTask")
        )
        input_: capo_partnercentral_account.types.start_qualifications_association_task_request.StartQualificationsAssociationTaskRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "primary_partner": primary_partner,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_qualifications_disassociation_task(
        self,
        *,
        catalog: "capo_partnercentral_account.types.catalog.Catalog",
        identifier: "capo_partnercentral_account.types.partner_identifier.PartnerIdentifier",
        associated_partner: "capo_partnercentral_account.types.qualifications_association_partner.QualificationsAssociationPartner",
        config_overrides: Optional[AsyncPartnerCentralAccountClientConfig] = None,
        client_token: Optional[
            "capo_partnercentral_account.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_partnercentral_account.types.start_qualifications_disassociation_task_response.StartQualificationsDisassociationTaskResponse":
        """<p>Initiates an asynchronous task to disassociate your partner qualifications from a primary account. You must currently be associated and cannot disassociate if you are the primary partner. Use <code>GetQualificationsDisassociationTask</code> to monitor task progress.</p>

        Args:
            catalog (str): <p>The catalog in which to perform the qualifications disassociation. Valid values: <code>AWS</code>, <code>Sandbox</code>.</p>
            identifier (str): <p>Your partner identifier. You can provide either a partner ID (for example, <code>partner-abc123</code>) or a partner ARN. You must own this identifier.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            associated_partner (capo_partnercentral_account.types.qualifications_association_partner.QualificationsAssociationPartner): <p>The primary partner's profile and account identifier that you are currently associated with and will disassociate from. You must provide at least one of <code>ProfileId</code> or <code>AccountId</code>. The specified partner must match your current primary association.</p>

        Raises:
            capo_partnercentral_account.errors.access_denied_exception.AccessDeniedException: <p>The request was denied due to insufficient permissions. The caller does not have the required permissions to perform this operation.</p>
            capo_partnercentral_account.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. This typically occurs when trying to create a resource that already exists or modify a resource that has been changed by another process.</p>
            capo_partnercentral_account.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred while processing the request. This is typically a temporary condition and the request may be retried.</p>
            capo_partnercentral_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource could not be found. This may occur when referencing a resource that does not exist or has been deleted.</p>
            capo_partnercentral_account.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests being sent in a short period of time. The client should implement exponential backoff and retry the request.</p>
            capo_partnercentral_account.errors.validation_exception.ValidationException: <p>The request failed validation. One or more input parameters are invalid, missing, or do not meet the required format or constraints.</p>
            capo_partnercentral_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_partnercentral_account.types.start_qualifications_disassociation_task_request.StartQualificationsDisassociationTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_partnercentral_account.types.start_qualifications_disassociation_task_response.StartQualificationsDisassociationTaskResponse"
        ]:
            import capo_partnercentral_account._operations.partner_central_account.start_qualifications_disassociation_task

            (
                output,
                http_response,
            ) = await capo_partnercentral_account._operations.partner_central_account.start_qualifications_disassociation_task.async_start_qualifications_disassociation_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartQualificationsDisassociationTask")
        )
        input_: capo_partnercentral_account.types.start_qualifications_disassociation_task_request.StartQualificationsDisassociationTaskRequest = {
            "catalog": catalog,
            "identifier": identifier,
            "associated_partner": associated_partner,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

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
