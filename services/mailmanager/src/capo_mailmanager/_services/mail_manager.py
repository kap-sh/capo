"""Generated from Smithy shape ``com.amazonaws.mailmanager#MailManagerSvc``."""

import datetime
import uuid
import warnings
from collections.abc import Iterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import BaseHandler, Client

import capo_mailmanager._auth._signers
import capo_mailmanager._auth._sigv4
from capo_mailmanager._auth._identity import Credentials
from capo_mailmanager._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_mailmanager._auth._zapros_handler import AuthMiddleware
from capo_mailmanager._pagination import resolve_path as _resolve_path
from capo_mailmanager._resources.mail_manager_svc.addon_instance_resource import (
    AddonInstanceResource,
)
from capo_mailmanager._resources.mail_manager_svc.addon_subscription_resource import (
    AddonSubscriptionResource,
)
from capo_mailmanager._resources.mail_manager_svc.address_list_resource import (
    AddressListResource,
)
from capo_mailmanager._resources.mail_manager_svc.archive_resource import (
    ArchiveResource,
)
from capo_mailmanager._resources.mail_manager_svc.ingress_point_resource import (
    IngressPointResource,
)
from capo_mailmanager._resources.mail_manager_svc.relay_resource import RelayResource
from capo_mailmanager._resources.mail_manager_svc.rule_set_resource import (
    RuleSetResource,
)
from capo_mailmanager._resources.mail_manager_svc.traffic_policy_resource import (
    TrafficPolicyResource,
)
from capo_mailmanager._services._aws_config import aws_config
from capo_mailmanager._services._pipeline import (
    Interceptor,
    OperationLogging,
    OperationOptions,
    OperationRequest,
    OperationResponse,
    ThreadSafeRateLimiter,
    ThreadSafeRetryQuota,
    execute_pipeline,
    log_operation,
    rate_limit,
    retry,
)

if TYPE_CHECKING:
    import capo_mailmanager.types.accept_action
    import capo_mailmanager.types.addon_instance
    import capo_mailmanager.types.addon_instance_id
    import capo_mailmanager.types.addon_name
    import capo_mailmanager.types.addon_subscription
    import capo_mailmanager.types.addon_subscription_id
    import capo_mailmanager.types.address
    import capo_mailmanager.types.address_filter
    import capo_mailmanager.types.address_list
    import capo_mailmanager.types.address_list_id
    import capo_mailmanager.types.address_list_name
    import capo_mailmanager.types.address_page_size
    import capo_mailmanager.types.archive
    import capo_mailmanager.types.archive_filters
    import capo_mailmanager.types.archive_id
    import capo_mailmanager.types.archive_id_string
    import capo_mailmanager.types.archive_name_string
    import capo_mailmanager.types.archive_retention
    import capo_mailmanager.types.archived_message_id
    import capo_mailmanager.types.create_addon_instance_request
    import capo_mailmanager.types.create_addon_instance_response
    import capo_mailmanager.types.create_addon_subscription_request
    import capo_mailmanager.types.create_addon_subscription_response
    import capo_mailmanager.types.create_address_list_import_job_request
    import capo_mailmanager.types.create_address_list_import_job_response
    import capo_mailmanager.types.create_address_list_request
    import capo_mailmanager.types.create_address_list_response
    import capo_mailmanager.types.create_archive_request
    import capo_mailmanager.types.create_archive_response
    import capo_mailmanager.types.create_ingress_point_request
    import capo_mailmanager.types.create_ingress_point_response
    import capo_mailmanager.types.create_relay_request
    import capo_mailmanager.types.create_relay_response
    import capo_mailmanager.types.create_rule_set_request
    import capo_mailmanager.types.create_rule_set_response
    import capo_mailmanager.types.create_traffic_policy_request
    import capo_mailmanager.types.create_traffic_policy_response
    import capo_mailmanager.types.delete_addon_instance_request
    import capo_mailmanager.types.delete_addon_instance_response
    import capo_mailmanager.types.delete_addon_subscription_request
    import capo_mailmanager.types.delete_addon_subscription_response
    import capo_mailmanager.types.delete_address_list_request
    import capo_mailmanager.types.delete_address_list_response
    import capo_mailmanager.types.delete_archive_request
    import capo_mailmanager.types.delete_archive_response
    import capo_mailmanager.types.delete_ingress_point_request
    import capo_mailmanager.types.delete_ingress_point_response
    import capo_mailmanager.types.delete_relay_request
    import capo_mailmanager.types.delete_relay_response
    import capo_mailmanager.types.delete_rule_set_request
    import capo_mailmanager.types.delete_rule_set_response
    import capo_mailmanager.types.delete_traffic_policy_request
    import capo_mailmanager.types.delete_traffic_policy_response
    import capo_mailmanager.types.deregister_member_from_address_list_request
    import capo_mailmanager.types.deregister_member_from_address_list_response
    import capo_mailmanager.types.export_destination_configuration
    import capo_mailmanager.types.export_id
    import capo_mailmanager.types.export_max_results
    import capo_mailmanager.types.export_summary
    import capo_mailmanager.types.get_addon_instance_request
    import capo_mailmanager.types.get_addon_instance_response
    import capo_mailmanager.types.get_addon_subscription_request
    import capo_mailmanager.types.get_addon_subscription_response
    import capo_mailmanager.types.get_address_list_import_job_request
    import capo_mailmanager.types.get_address_list_import_job_response
    import capo_mailmanager.types.get_address_list_request
    import capo_mailmanager.types.get_address_list_response
    import capo_mailmanager.types.get_archive_export_request
    import capo_mailmanager.types.get_archive_export_response
    import capo_mailmanager.types.get_archive_message_content_request
    import capo_mailmanager.types.get_archive_message_content_response
    import capo_mailmanager.types.get_archive_message_request
    import capo_mailmanager.types.get_archive_message_response
    import capo_mailmanager.types.get_archive_request
    import capo_mailmanager.types.get_archive_response
    import capo_mailmanager.types.get_archive_search_request
    import capo_mailmanager.types.get_archive_search_response
    import capo_mailmanager.types.get_archive_search_results_request
    import capo_mailmanager.types.get_archive_search_results_response
    import capo_mailmanager.types.get_ingress_point_request
    import capo_mailmanager.types.get_ingress_point_response
    import capo_mailmanager.types.get_member_of_address_list_request
    import capo_mailmanager.types.get_member_of_address_list_response
    import capo_mailmanager.types.get_relay_request
    import capo_mailmanager.types.get_relay_response
    import capo_mailmanager.types.get_rule_set_request
    import capo_mailmanager.types.get_rule_set_response
    import capo_mailmanager.types.get_traffic_policy_request
    import capo_mailmanager.types.get_traffic_policy_response
    import capo_mailmanager.types.idempotency_token
    import capo_mailmanager.types.import_data_format
    import capo_mailmanager.types.import_job
    import capo_mailmanager.types.ingress_point
    import capo_mailmanager.types.ingress_point_configuration
    import capo_mailmanager.types.ingress_point_id
    import capo_mailmanager.types.ingress_point_name
    import capo_mailmanager.types.ingress_point_status_to_update
    import capo_mailmanager.types.ingress_point_type
    import capo_mailmanager.types.job_id
    import capo_mailmanager.types.job_name
    import capo_mailmanager.types.kms_key_arn
    import capo_mailmanager.types.list_addon_instances_request
    import capo_mailmanager.types.list_addon_instances_response
    import capo_mailmanager.types.list_addon_subscriptions_request
    import capo_mailmanager.types.list_addon_subscriptions_response
    import capo_mailmanager.types.list_address_list_import_jobs_request
    import capo_mailmanager.types.list_address_list_import_jobs_response
    import capo_mailmanager.types.list_address_lists_request
    import capo_mailmanager.types.list_address_lists_response
    import capo_mailmanager.types.list_archive_exports_request
    import capo_mailmanager.types.list_archive_exports_response
    import capo_mailmanager.types.list_archive_searches_request
    import capo_mailmanager.types.list_archive_searches_response
    import capo_mailmanager.types.list_archives_request
    import capo_mailmanager.types.list_archives_response
    import capo_mailmanager.types.list_ingress_points_request
    import capo_mailmanager.types.list_ingress_points_response
    import capo_mailmanager.types.list_members_of_address_list_request
    import capo_mailmanager.types.list_members_of_address_list_response
    import capo_mailmanager.types.list_relays_request
    import capo_mailmanager.types.list_relays_response
    import capo_mailmanager.types.list_rule_sets_request
    import capo_mailmanager.types.list_rule_sets_response
    import capo_mailmanager.types.list_tags_for_resource_request
    import capo_mailmanager.types.list_tags_for_resource_response
    import capo_mailmanager.types.list_traffic_policies_request
    import capo_mailmanager.types.list_traffic_policies_response
    import capo_mailmanager.types.max_message_size_bytes
    import capo_mailmanager.types.network_configuration
    import capo_mailmanager.types.page_size
    import capo_mailmanager.types.pagination_token
    import capo_mailmanager.types.policy_statement_list
    import capo_mailmanager.types.register_member_to_address_list_request
    import capo_mailmanager.types.register_member_to_address_list_response
    import capo_mailmanager.types.relay
    import capo_mailmanager.types.relay_authentication
    import capo_mailmanager.types.relay_id
    import capo_mailmanager.types.relay_name
    import capo_mailmanager.types.relay_server_name
    import capo_mailmanager.types.relay_server_port
    import capo_mailmanager.types.rule_set
    import capo_mailmanager.types.rule_set_filter
    import capo_mailmanager.types.rule_set_id
    import capo_mailmanager.types.rule_set_name
    import capo_mailmanager.types.rules
    import capo_mailmanager.types.saved_address
    import capo_mailmanager.types.search_id
    import capo_mailmanager.types.search_max_results
    import capo_mailmanager.types.search_summary
    import capo_mailmanager.types.start_address_list_import_job_request
    import capo_mailmanager.types.start_address_list_import_job_response
    import capo_mailmanager.types.start_archive_export_request
    import capo_mailmanager.types.start_archive_export_response
    import capo_mailmanager.types.start_archive_search_request
    import capo_mailmanager.types.start_archive_search_response
    import capo_mailmanager.types.stop_address_list_import_job_request
    import capo_mailmanager.types.stop_address_list_import_job_response
    import capo_mailmanager.types.stop_archive_export_request
    import capo_mailmanager.types.stop_archive_export_response
    import capo_mailmanager.types.stop_archive_search_request
    import capo_mailmanager.types.stop_archive_search_response
    import capo_mailmanager.types.tag_key_list
    import capo_mailmanager.types.tag_list
    import capo_mailmanager.types.tag_resource_request
    import capo_mailmanager.types.tag_resource_response
    import capo_mailmanager.types.taggable_resource_arn
    import capo_mailmanager.types.tls_policy
    import capo_mailmanager.types.traffic_policy
    import capo_mailmanager.types.traffic_policy_id
    import capo_mailmanager.types.traffic_policy_name
    import capo_mailmanager.types.trust_store_response_option
    import capo_mailmanager.types.untag_resource_request
    import capo_mailmanager.types.untag_resource_response
    import capo_mailmanager.types.update_archive_request
    import capo_mailmanager.types.update_archive_response
    import capo_mailmanager.types.update_ingress_point_request
    import capo_mailmanager.types.update_ingress_point_response
    import capo_mailmanager.types.update_relay_request
    import capo_mailmanager.types.update_relay_response
    import capo_mailmanager.types.update_rule_set_request
    import capo_mailmanager.types.update_rule_set_response
    import capo_mailmanager.types.update_traffic_policy_request
    import capo_mailmanager.types.update_traffic_policy_response


class MailManagerClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[Interceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_0", "rpcv2Cbor"]
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class MailManagerClient:
    """A client for the ``MailManager`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        protocol: The wire protocol to call the service with. ``"rpcv2Cbor"`` needs the ``cbor`` extra.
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
        http_handler: BaseHandler | None = None,
        operation_interceptors: Iterable[Interceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        protocol: Literal["awsJson1_0", "rpcv2Cbor"] = "awsJson1_0",
        region: str | None = None,
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = Client(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = ThreadSafeRetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = ThreadSafeRateLimiter()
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
                Client(raw_handler), region=region
            )
        self._config = MailManagerClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "protocol": protocol,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.addon_instance_resource = AddonInstanceResource(self)
        self.addon_subscription_resource = AddonSubscriptionResource(self)
        self.address_list_resource = AddressListResource(self)
        self.archive_resource = ArchiveResource(self)
        self.ingress_point_resource = IngressPointResource(self)
        self.relay_resource = RelayResource(self)
        self.rule_set_resource = RuleSetResource(self)
        self.traffic_policy_resource = TrafficPolicyResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[MailManagerClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[Interceptor[Any, Any]], OperationOptions]:
        overrides: MailManagerClientConfig = config_overrides or {}
        interceptors_: list[Interceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(log_operation(operation_logging))
        interceptors_.append(retry())
        interceptors_.append(rate_limit())
        options_: OperationOptions = OperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
            protocol=overrides.get(
                "protocol", self._config.get("protocol", "awsJson1_0")
            ),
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

    def create_address_list_import_job(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        name: "capo_mailmanager.types.job_name.JobName",
        import_data_format: "capo_mailmanager.types.import_data_format.ImportDataFormat",
        config_overrides: Optional[MailManagerClientConfig] = None,
        client_token: Optional[
            "capo_mailmanager.types.idempotency_token.IdempotencyToken"
        ] = None,
    ) -> "capo_mailmanager.types.create_address_list_import_job_response.CreateAddressListImportJobResponse":
        """<p>Creates an import job for an address list.</p>

        Args:
            client_token (str, optional): <p>A unique token that Amazon SES uses to recognize subsequent retries of the same request.</p>
            address_list_id (str): <p>The unique identifier of the address list for importing addresses to.</p>
            name (str): <p>A user-friendly name for the import job.</p>
            import_data_format (capo_mailmanager.types.import_data_format.ImportDataFormat): <p>The format of the input for an import job.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.create_address_list_import_job_request.CreateAddressListImportJobRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.create_address_list_import_job_response.CreateAddressListImportJobResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_address_list_import_job

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_address_list_import_job.create_address_list_import_job(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_address_list_import_job

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_address_list_import_job.create_address_list_import_job(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mailmanager.types.create_address_list_import_job_response.CreateAddressListImportJobResponse",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.create_address_list_import_job_response

            return capo_mailmanager.types.create_address_list_import_job_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateAddressListImportJob", redact_output=_redact_output
            ),
        )
        input_: capo_mailmanager.types.create_address_list_import_job_request.CreateAddressListImportJobRequest = {
            "address_list_id": address_list_id,
            "name": name,
            "import_data_format": import_data_format,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def deregister_member_from_address_list(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        address: "capo_mailmanager.types.address.Address",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.deregister_member_from_address_list_response.DeregisterMemberFromAddressListResponse":
        """<p>Removes a member from an address list.</p>

        Args:
            address_list_id (str): <p>The unique identifier of the address list to remove the address from.</p>
            address (str): <p>The address to be removed from the address list.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.deregister_member_from_address_list_request.DeregisterMemberFromAddressListRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.deregister_member_from_address_list_response.DeregisterMemberFromAddressListResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.deregister_member_from_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.deregister_member_from_address_list.deregister_member_from_address_list(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.deregister_member_from_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.deregister_member_from_address_list.deregister_member_from_address_list(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mailmanager.types.deregister_member_from_address_list_request.DeregisterMemberFromAddressListRequest",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.deregister_member_from_address_list_request

            return capo_mailmanager.types.deregister_member_from_address_list_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DeregisterMemberFromAddressList", redact_input=_redact_input
            ),
        )
        input_: capo_mailmanager.types.deregister_member_from_address_list_request.DeregisterMemberFromAddressListRequest = {
            "address_list_id": address_list_id,
            "address": address,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_address_list_import_job(
        self,
        *,
        job_id: "capo_mailmanager.types.job_id.JobId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_address_list_import_job_response.GetAddressListImportJobResponse":
        """<p>Fetch attributes of an import job.</p>

        Args:
            job_id (str): <p>The identifier of the import job that needs to be retrieved.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_address_list_import_job_request.GetAddressListImportJobRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_address_list_import_job_response.GetAddressListImportJobResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_address_list_import_job

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_address_list_import_job.get_address_list_import_job(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_address_list_import_job

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_address_list_import_job.get_address_list_import_job(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mailmanager.types.get_address_list_import_job_response.GetAddressListImportJobResponse",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.get_address_list_import_job_response

            return capo_mailmanager.types.get_address_list_import_job_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAddressListImportJob", redact_output=_redact_output),
        )
        input_: capo_mailmanager.types.get_address_list_import_job_request.GetAddressListImportJobRequest = {
            "job_id": job_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_archive_export(
        self,
        *,
        export_id: "capo_mailmanager.types.export_id.ExportId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_archive_export_response.GetArchiveExportResponse":
        """<p>Retrieves the details and current status of a specific email archive export job.</p>

        Args:
            export_id (str): <p>The identifier of the export job to get details for.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_archive_export_request.GetArchiveExportRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_archive_export_response.GetArchiveExportResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_export

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_export.get_archive_export(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_export

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_export.get_archive_export(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetArchiveExport")
        )
        input_: capo_mailmanager.types.get_archive_export_request.GetArchiveExportRequest = {
            "export_id": export_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_archive_message(
        self,
        *,
        archived_message_id: "capo_mailmanager.types.archived_message_id.ArchivedMessageId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> (
        "capo_mailmanager.types.get_archive_message_response.GetArchiveMessageResponse"
    ):
        """<p>Returns a pre-signed URL that provides temporary download access to the specific email message stored in the archive. </p>

        Args:
            archived_message_id (str): <p>The unique identifier of the archived email message.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_archive_message_request.GetArchiveMessageRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_archive_message_response.GetArchiveMessageResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_message

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_message.get_archive_message(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_message

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_message.get_archive_message(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mailmanager.types.get_archive_message_response.GetArchiveMessageResponse",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.get_archive_message_response

            return (
                capo_mailmanager.types.get_archive_message_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetArchiveMessage", redact_output=_redact_output),
        )
        input_: capo_mailmanager.types.get_archive_message_request.GetArchiveMessageRequest = {
            "archived_message_id": archived_message_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_archive_message_content(
        self,
        *,
        archived_message_id: "capo_mailmanager.types.archived_message_id.ArchivedMessageId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_archive_message_content_response.GetArchiveMessageContentResponse":
        """<p>Returns the textual content of a specific email message stored in the archive. Attachments are not included. </p>

        Args:
            archived_message_id (str): <p>The unique identifier of the archived email message.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_archive_message_content_request.GetArchiveMessageContentRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_archive_message_content_response.GetArchiveMessageContentResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_message_content

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_message_content.get_archive_message_content(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_message_content

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_message_content.get_archive_message_content(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetArchiveMessageContent")
        )
        input_: capo_mailmanager.types.get_archive_message_content_request.GetArchiveMessageContentRequest = {
            "archived_message_id": archived_message_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_archive_search(
        self,
        *,
        search_id: "capo_mailmanager.types.search_id.SearchId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_archive_search_response.GetArchiveSearchResponse":
        """<p>Retrieves the details and current status of a specific email archive search job.</p>

        Args:
            search_id (str): <p>The identifier of the search job to get details for.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_archive_search_request.GetArchiveSearchRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_archive_search_response.GetArchiveSearchResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_search

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_search.get_archive_search(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_search

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_search.get_archive_search(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetArchiveSearch")
        )
        input_: capo_mailmanager.types.get_archive_search_request.GetArchiveSearchRequest = {
            "search_id": search_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_archive_search_results(
        self,
        *,
        search_id: "capo_mailmanager.types.search_id.SearchId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_archive_search_results_response.GetArchiveSearchResultsResponse":
        """<p>Returns the results of a completed email archive search job.</p>

        Args:
            search_id (str): <p>The identifier of the completed search job.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_archive_search_results_request.GetArchiveSearchResultsRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_archive_search_results_response.GetArchiveSearchResultsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_search_results

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive_search_results.get_archive_search_results(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_search_results

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive_search_results.get_archive_search_results(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mailmanager.types.get_archive_search_results_response.GetArchiveSearchResultsResponse",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.get_archive_search_results_response

            return capo_mailmanager.types.get_archive_search_results_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetArchiveSearchResults", redact_output=_redact_output),
        )
        input_: capo_mailmanager.types.get_archive_search_results_request.GetArchiveSearchResultsRequest = {
            "search_id": search_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_member_of_address_list(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        address: "capo_mailmanager.types.address.Address",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_member_of_address_list_response.GetMemberOfAddressListResponse":
        """<p>Fetch attributes of a member in an address list.</p>

        Args:
            address_list_id (str): <p>The unique identifier of the address list to retrieve the address from.</p>
            address (str): <p>The address to be retrieved from the address list.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_member_of_address_list_request.GetMemberOfAddressListRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_member_of_address_list_response.GetMemberOfAddressListResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_member_of_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_member_of_address_list.get_member_of_address_list(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_member_of_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_member_of_address_list.get_member_of_address_list(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mailmanager.types.get_member_of_address_list_request.GetMemberOfAddressListRequest",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.get_member_of_address_list_request

            return capo_mailmanager.types.get_member_of_address_list_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_mailmanager.types.get_member_of_address_list_response.GetMemberOfAddressListResponse",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.get_member_of_address_list_response

            return capo_mailmanager.types.get_member_of_address_list_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetMemberOfAddressList",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_mailmanager.types.get_member_of_address_list_request.GetMemberOfAddressListRequest = {
            "address_list_id": address_list_id,
            "address": address,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_address_list_import_jobs(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "capo_mailmanager.types.list_address_list_import_jobs_response.ListAddressListImportJobsResponse":
        """<p>Lists jobs for an address list.</p>

        Args:
            address_list_id (str): <p>The unique identifier of the address list for listing import jobs.</p>
            next_token (str, optional): <p>If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results.</p>
            page_size (int, optional): <p>The maximum number of import jobs that are returned per call. You can use NextToken to retrieve the next page of jobs.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_address_list_import_jobs_request.ListAddressListImportJobsRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_address_list_import_jobs_response.ListAddressListImportJobsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_address_list_import_jobs

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_address_list_import_jobs.list_address_list_import_jobs(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_address_list_import_jobs

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_address_list_import_jobs.list_address_list_import_jobs(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mailmanager.types.list_address_list_import_jobs_response.ListAddressListImportJobsResponse",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.list_address_list_import_jobs_response

            return capo_mailmanager.types.list_address_list_import_jobs_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAddressListImportJobs", redact_output=_redact_output),
        )
        input_: capo_mailmanager.types.list_address_list_import_jobs_request.ListAddressListImportJobsRequest = {
            "address_list_id": address_list_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_address_list_import_jobs(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "Iterator[capo_mailmanager.types.import_job.ImportJob]":
        _token = next_token
        while True:
            _response = self.list_address_list_import_jobs(
                config_overrides=config_overrides,
                address_list_id=address_list_id,
                next_token=_token,
                page_size=page_size,
            )
            _page = _resolve_path(_response, ("import_jobs",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def list_archive_exports(
        self,
        *,
        archive_id: "capo_mailmanager.types.archive_id.ArchiveId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "capo_mailmanager.types.list_archive_exports_response.ListArchiveExportsResponse":
        """<p>Returns a list of email archive export jobs.</p>

        Args:
            archive_id (str): <p>The identifier of the archive.</p>
            next_token (str, optional): <p>If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. </p>
            page_size (int, optional): <p>The maximum number of archive export jobs that are returned per call. You can use NextToken to obtain further pages of archives. </p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_archive_exports_request.ListArchiveExportsRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_archive_exports_response.ListArchiveExportsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_archive_exports

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_archive_exports.list_archive_exports(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_archive_exports

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_archive_exports.list_archive_exports(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListArchiveExports")
        )
        input_: capo_mailmanager.types.list_archive_exports_request.ListArchiveExportsRequest = {
            "archive_id": archive_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_archive_exports(
        self,
        *,
        archive_id: "capo_mailmanager.types.archive_id.ArchiveId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "Iterator[capo_mailmanager.types.export_summary.ExportSummary]":
        _token = next_token
        while True:
            _response = self.list_archive_exports(
                config_overrides=config_overrides,
                archive_id=archive_id,
                next_token=_token,
                page_size=page_size,
            )
            _page = _resolve_path(_response, ("exports",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def list_archive_searches(
        self,
        *,
        archive_id: "capo_mailmanager.types.archive_id.ArchiveId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "capo_mailmanager.types.list_archive_searches_response.ListArchiveSearchesResponse":
        """<p>Returns a list of email archive search jobs.</p>

        Args:
            archive_id (str): <p>The identifier of the archive.</p>
            next_token (str, optional): <p>If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. </p>
            page_size (int, optional): <p>The maximum number of archive search jobs that are returned per call. You can use NextToken to obtain further pages of archives. </p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_archive_searches_request.ListArchiveSearchesRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_archive_searches_response.ListArchiveSearchesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_archive_searches

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_archive_searches.list_archive_searches(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_archive_searches

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_archive_searches.list_archive_searches(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListArchiveSearches")
        )
        input_: capo_mailmanager.types.list_archive_searches_request.ListArchiveSearchesRequest = {
            "archive_id": archive_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_archive_searches(
        self,
        *,
        archive_id: "capo_mailmanager.types.archive_id.ArchiveId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "Iterator[capo_mailmanager.types.search_summary.SearchSummary]":
        _token = next_token
        while True:
            _response = self.list_archive_searches(
                config_overrides=config_overrides,
                archive_id=archive_id,
                next_token=_token,
                page_size=page_size,
            )
            _page = _resolve_path(_response, ("searches",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def list_members_of_address_list(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        filter: Optional["capo_mailmanager.types.address_filter.AddressFilter"] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional[
            "capo_mailmanager.types.address_page_size.AddressPageSize"
        ] = None,
    ) -> "capo_mailmanager.types.list_members_of_address_list_response.ListMembersOfAddressListResponse":
        """<p>Lists members of an address list.</p>

        Args:
            address_list_id (str): <p>The unique identifier of the address list to list the addresses from.</p>
            filter (capo_mailmanager.types.address_filter.AddressFilter, optional): <p>Filter to be used to limit the results.</p>
            next_token (str, optional): <p>If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results.</p>
            page_size (int, optional): <p>The maximum number of address list members that are returned per call. You can use NextToken to retrieve the next page of members.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_members_of_address_list_request.ListMembersOfAddressListRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_members_of_address_list_response.ListMembersOfAddressListResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_members_of_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_members_of_address_list.list_members_of_address_list(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_members_of_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_members_of_address_list.list_members_of_address_list(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mailmanager.types.list_members_of_address_list_request.ListMembersOfAddressListRequest",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.list_members_of_address_list_request

            return capo_mailmanager.types.list_members_of_address_list_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_mailmanager.types.list_members_of_address_list_response.ListMembersOfAddressListResponse",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.list_members_of_address_list_response

            return capo_mailmanager.types.list_members_of_address_list_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListMembersOfAddressList",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_mailmanager.types.list_members_of_address_list_request.ListMembersOfAddressListRequest = {
            "address_list_id": address_list_id
        }
        if filter is not None:
            input_["filter"] = filter
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_members_of_address_list(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        filter: Optional["capo_mailmanager.types.address_filter.AddressFilter"] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional[
            "capo_mailmanager.types.address_page_size.AddressPageSize"
        ] = None,
    ) -> "Iterator[capo_mailmanager.types.saved_address.SavedAddress]":
        _token = next_token
        while True:
            _response = self.list_members_of_address_list(
                config_overrides=config_overrides,
                address_list_id=address_list_id,
                filter=filter,
                next_token=_token,
                page_size=page_size,
            )
            _page = _resolve_path(_response, ("addresses",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_mailmanager.types.taggable_resource_arn.TaggableResourceArn",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p> Retrieves the list of tags (keys and values) assigned to the resource. </p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to retrieve tags from.</p>

        Raises:
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_tags_for_resource

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_tags_for_resource.list_tags_for_resource(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_tags_for_resource

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_tags_for_resource.list_tags_for_resource(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_mailmanager.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def register_member_to_address_list(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        address: "capo_mailmanager.types.address.Address",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.register_member_to_address_list_response.RegisterMemberToAddressListResponse":
        """<p>Adds a member to an address list.</p>

        Args:
            address_list_id (str): <p>The unique identifier of the address list where the address should be added.</p>
            address (str): <p>The address to be added to the address list.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.register_member_to_address_list_request.RegisterMemberToAddressListRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.register_member_to_address_list_response.RegisterMemberToAddressListResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.register_member_to_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.register_member_to_address_list.register_member_to_address_list(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.register_member_to_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.register_member_to_address_list.register_member_to_address_list(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mailmanager.types.register_member_to_address_list_request.RegisterMemberToAddressListRequest",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.register_member_to_address_list_request

            return capo_mailmanager.types.register_member_to_address_list_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("RegisterMemberToAddressList", redact_input=_redact_input),
        )
        input_: capo_mailmanager.types.register_member_to_address_list_request.RegisterMemberToAddressListRequest = {
            "address_list_id": address_list_id,
            "address": address,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def start_address_list_import_job(
        self,
        *,
        job_id: "capo_mailmanager.types.job_id.JobId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.start_address_list_import_job_response.StartAddressListImportJobResponse":
        """<p>Starts an import job for an address list.</p>

        Args:
            job_id (str): <p>The identifier of the import job that needs to be started.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.start_address_list_import_job_request.StartAddressListImportJobRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.start_address_list_import_job_response.StartAddressListImportJobResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.start_address_list_import_job

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.start_address_list_import_job.start_address_list_import_job(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.start_address_list_import_job

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.start_address_list_import_job.start_address_list_import_job(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartAddressListImportJob")
        )
        input_: capo_mailmanager.types.start_address_list_import_job_request.StartAddressListImportJobRequest = {
            "job_id": job_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def start_archive_export(
        self,
        *,
        archive_id: "capo_mailmanager.types.archive_id.ArchiveId",
        from_timestamp: datetime.datetime,
        to_timestamp: datetime.datetime,
        export_destination_configuration: "capo_mailmanager.types.export_destination_configuration.ExportDestinationConfiguration",
        config_overrides: Optional[MailManagerClientConfig] = None,
        filters: Optional[
            "capo_mailmanager.types.archive_filters.ArchiveFilters"
        ] = None,
        max_results: Optional[
            "capo_mailmanager.types.export_max_results.ExportMaxResults"
        ] = None,
        include_metadata: Optional[bool] = None,
    ) -> "capo_mailmanager.types.start_archive_export_response.StartArchiveExportResponse":
        """<p>Initiates an export of emails from the specified archive.</p>

        Args:
            archive_id (str): <p>The identifier of the archive to export emails from.</p>
            filters (capo_mailmanager.types.archive_filters.ArchiveFilters, optional): <p>Criteria to filter which emails are included in the export.</p>
            from_timestamp (datetime.datetime): <p>The start of the timestamp range to include emails from.</p>
            to_timestamp (datetime.datetime): <p>The end of the timestamp range to include emails from.</p>
            max_results (int, optional): <p>The maximum number of email items to include in the export.</p>
            export_destination_configuration (capo_mailmanager.types.export_destination_configuration.ExportDestinationConfiguration): <p>Details on where to deliver the exported email data.</p>
            include_metadata (bool, optional): <p>Whether to include message metadata as JSON files in the export.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.start_archive_export_request.StartArchiveExportRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.start_archive_export_response.StartArchiveExportResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.start_archive_export

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.start_archive_export.start_archive_export(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.start_archive_export

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.start_archive_export.start_archive_export(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartArchiveExport")
        )
        input_: capo_mailmanager.types.start_archive_export_request.StartArchiveExportRequest = {
            "archive_id": archive_id,
            "from_timestamp": from_timestamp,
            "to_timestamp": to_timestamp,
            "export_destination_configuration": export_destination_configuration,
        }
        if filters is not None:
            input_["filters"] = filters
        if max_results is not None:
            input_["max_results"] = max_results
        if include_metadata is not None:
            input_["include_metadata"] = include_metadata

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def start_archive_search(
        self,
        *,
        archive_id: "capo_mailmanager.types.archive_id.ArchiveId",
        from_timestamp: datetime.datetime,
        to_timestamp: datetime.datetime,
        max_results: "capo_mailmanager.types.search_max_results.SearchMaxResults",
        config_overrides: Optional[MailManagerClientConfig] = None,
        filters: Optional[
            "capo_mailmanager.types.archive_filters.ArchiveFilters"
        ] = None,
    ) -> "capo_mailmanager.types.start_archive_search_response.StartArchiveSearchResponse":
        """<p>Initiates a search across emails in the specified archive.</p>

        Args:
            archive_id (str): <p>The identifier of the archive to search emails in.</p>
            filters (capo_mailmanager.types.archive_filters.ArchiveFilters, optional): <p>Criteria to filter which emails are included in the search results.</p>
            from_timestamp (datetime.datetime): <p>The start timestamp of the range to search emails from.</p>
            to_timestamp (datetime.datetime): <p>The end timestamp of the range to search emails from.</p>
            max_results (int): <p>The maximum number of search results to return.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.start_archive_search_request.StartArchiveSearchRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.start_archive_search_response.StartArchiveSearchResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.start_archive_search

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.start_archive_search.start_archive_search(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.start_archive_search

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.start_archive_search.start_archive_search(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartArchiveSearch")
        )
        input_: capo_mailmanager.types.start_archive_search_request.StartArchiveSearchRequest = {
            "archive_id": archive_id,
            "from_timestamp": from_timestamp,
            "to_timestamp": to_timestamp,
            "max_results": max_results,
        }
        if filters is not None:
            input_["filters"] = filters

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def stop_address_list_import_job(
        self,
        *,
        job_id: "capo_mailmanager.types.job_id.JobId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.stop_address_list_import_job_response.StopAddressListImportJobResponse":
        """<p>Stops an ongoing import job for an address list.</p>

        Args:
            job_id (str): <p>The identifier of the import job that needs to be stopped.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.stop_address_list_import_job_request.StopAddressListImportJobRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.stop_address_list_import_job_response.StopAddressListImportJobResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.stop_address_list_import_job

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.stop_address_list_import_job.stop_address_list_import_job(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.stop_address_list_import_job

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.stop_address_list_import_job.stop_address_list_import_job(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopAddressListImportJob")
        )
        input_: capo_mailmanager.types.stop_address_list_import_job_request.StopAddressListImportJobRequest = {
            "job_id": job_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def stop_archive_export(
        self,
        *,
        export_id: "capo_mailmanager.types.export_id.ExportId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> (
        "capo_mailmanager.types.stop_archive_export_response.StopArchiveExportResponse"
    ):
        """<p>Stops an in-progress export of emails from an archive.</p>

        Args:
            export_id (str): <p>The identifier of the export job to stop.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.stop_archive_export_request.StopArchiveExportRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.stop_archive_export_response.StopArchiveExportResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.stop_archive_export

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.stop_archive_export.stop_archive_export(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.stop_archive_export

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.stop_archive_export.stop_archive_export(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopArchiveExport")
        )
        input_: capo_mailmanager.types.stop_archive_export_request.StopArchiveExportRequest = {
            "export_id": export_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def stop_archive_search(
        self,
        *,
        search_id: "capo_mailmanager.types.search_id.SearchId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> (
        "capo_mailmanager.types.stop_archive_search_response.StopArchiveSearchResponse"
    ):
        """<p>Stops an in-progress archive search job.</p>

        Args:
            search_id (str): <p>The identifier of the search job to stop.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.stop_archive_search_request.StopArchiveSearchRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.stop_archive_search_response.StopArchiveSearchResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.stop_archive_search

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.stop_archive_search.stop_archive_search(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.stop_archive_search

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.stop_archive_search.stop_archive_search(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopArchiveSearch")
        )
        input_: capo_mailmanager.types.stop_archive_search_request.StopArchiveSearchRequest = {
            "search_id": search_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def tag_resource(
        self,
        *,
        resource_arn: "capo_mailmanager.types.taggable_resource_arn.TaggableResourceArn",
        tags: "capo_mailmanager.types.tag_list.TagList",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.tag_resource_response.TagResourceResponse":
        """<p> Adds one or more tags (keys and values) to a specified resource. </p>

        Args:
            resource_arn (str): <p> The Amazon Resource Name (ARN) of the resource that you want to tag. </p>
            tags (list[capo_mailmanager.types.tag.Tag]): <p> The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }. </p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.tag_resource_request.TagResourceRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.tag_resource_response.TagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.tag_resource

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.tag_resource.tag_resource(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.tag_resource

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.tag_resource.tag_resource(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_mailmanager.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "tags": tags,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def untag_resource(
        self,
        *,
        resource_arn: "capo_mailmanager.types.taggable_resource_arn.TaggableResourceArn",
        tag_keys: "capo_mailmanager.types.tag_key_list.TagKeyList",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.untag_resource_response.UntagResourceResponse":
        """<p> Remove one or more tags (keys and values) from a specified resource. </p>

        Args:
            resource_arn (str): <p> The Amazon Resource Name (ARN) of the resource that you want to untag. </p>
            tag_keys (list[str]): <p> The keys of the key-value pairs for the tag or tags you want to remove from the specified resource. </p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.untag_resource_request.UntagResourceRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.untag_resource_response.UntagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.untag_resource

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.untag_resource.untag_resource(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.untag_resource

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.untag_resource.untag_resource(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_mailmanager.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "tag_keys": tag_keys,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def create_addon_instance(
        self,
        *,
        addon_subscription_id: "capo_mailmanager.types.addon_subscription_id.AddonSubscriptionId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        client_token: Optional[
            "capo_mailmanager.types.idempotency_token.IdempotencyToken"
        ] = None,
        tags: Optional["capo_mailmanager.types.tag_list.TagList"] = None,
    ) -> "capo_mailmanager.types.create_addon_instance_response.CreateAddonInstanceResponse":
        """<p>Creates an Add On instance for the subscription indicated in the request. The resulting Amazon Resource Name (ARN) can be used in a conditional statement for a rule set or traffic policy. </p>

        Args:
            client_token (str, optional): <p>A unique token that Amazon SES uses to recognize subsequent retries of the same request.</p>
            addon_subscription_id (str): <p>The unique ID of a previously created subscription that an Add On instance is created for. You can only have one instance per subscription.</p>
            tags (list[capo_mailmanager.types.tag.Tag], optional): <p>The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.create_addon_instance_request.CreateAddonInstanceRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.create_addon_instance_response.CreateAddonInstanceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_addon_instance

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_addon_instance.create_addon_instance(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_addon_instance

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_addon_instance.create_addon_instance(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAddonInstance")
        )
        input_: capo_mailmanager.types.create_addon_instance_request.CreateAddonInstanceRequest = {
            "addon_subscription_id": addon_subscription_id
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_addon_instance(
        self,
        *,
        addon_instance_id: "capo_mailmanager.types.addon_instance_id.AddonInstanceId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_addon_instance_response.GetAddonInstanceResponse":
        """<p>Gets detailed information about an Add On instance.</p>

        Args:
            addon_instance_id (str): <p>The Add On instance ID to retrieve information for.</p>

        Raises:
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_addon_instance_request.GetAddonInstanceRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_addon_instance_response.GetAddonInstanceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_addon_instance

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_addon_instance.get_addon_instance(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_addon_instance

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_addon_instance.get_addon_instance(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAddonInstance")
        )
        input_: capo_mailmanager.types.get_addon_instance_request.GetAddonInstanceRequest = {
            "addon_instance_id": addon_instance_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_addon_instance(
        self,
        *,
        addon_instance_id: "capo_mailmanager.types.addon_instance_id.AddonInstanceId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.delete_addon_instance_response.DeleteAddonInstanceResponse":
        """<p>Deletes an Add On instance.</p>

        Args:
            addon_instance_id (str): <p>The Add On instance ID to delete.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.delete_addon_instance_request.DeleteAddonInstanceRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.delete_addon_instance_response.DeleteAddonInstanceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_addon_instance

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_addon_instance.delete_addon_instance(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_addon_instance

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_addon_instance.delete_addon_instance(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAddonInstance")
        )
        input_: capo_mailmanager.types.delete_addon_instance_request.DeleteAddonInstanceRequest = {
            "addon_instance_id": addon_instance_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_addon_instances(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "capo_mailmanager.types.list_addon_instances_response.ListAddonInstancesResponse":
        """<p>Lists all Add On instances in your account.</p>

        Args:
            next_token (str, optional): <p>If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results.</p>
            page_size (int, optional): <p>The maximum number of ingress endpoint resources that are returned per call. You can use NextToken to obtain further ingress endpoints. </p>

        Raises:
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_addon_instances_request.ListAddonInstancesRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_addon_instances_response.ListAddonInstancesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_addon_instances

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_addon_instances.list_addon_instances(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_addon_instances

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_addon_instances.list_addon_instances(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAddonInstances")
        )
        input_: capo_mailmanager.types.list_addon_instances_request.ListAddonInstancesRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_addon_instances(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "Iterator[capo_mailmanager.types.addon_instance.AddonInstance]":
        _token = next_token
        while True:
            _response = self.list_addon_instances(
                config_overrides=config_overrides,
                next_token=_token,
                page_size=page_size,
            )
            _page = _resolve_path(_response, ("addon_instances",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def create_addon_subscription(
        self,
        *,
        addon_name: "capo_mailmanager.types.addon_name.AddonName",
        config_overrides: Optional[MailManagerClientConfig] = None,
        client_token: Optional[
            "capo_mailmanager.types.idempotency_token.IdempotencyToken"
        ] = None,
        tags: Optional["capo_mailmanager.types.tag_list.TagList"] = None,
    ) -> "capo_mailmanager.types.create_addon_subscription_response.CreateAddonSubscriptionResponse":
        """<p>Creates a subscription for an Add On representing the acceptance of its terms of use and additional pricing. The subscription can then be used to create an instance for use in rule sets or traffic policies.</p>

        Args:
            client_token (str, optional): <p>A unique token that Amazon SES uses to recognize subsequent retries of the same request.</p>
            addon_name (str): <p>The name of the Add On to subscribe to. You can only have one subscription for each Add On name.</p>
            tags (list[capo_mailmanager.types.tag.Tag], optional): <p>The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.create_addon_subscription_request.CreateAddonSubscriptionRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.create_addon_subscription_response.CreateAddonSubscriptionResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_addon_subscription

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_addon_subscription.create_addon_subscription(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_addon_subscription

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_addon_subscription.create_addon_subscription(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAddonSubscription")
        )
        input_: capo_mailmanager.types.create_addon_subscription_request.CreateAddonSubscriptionRequest = {
            "addon_name": addon_name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_addon_subscription(
        self,
        *,
        addon_subscription_id: "capo_mailmanager.types.addon_subscription_id.AddonSubscriptionId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_addon_subscription_response.GetAddonSubscriptionResponse":
        """<p>Gets detailed information about an Add On subscription.</p>

        Args:
            addon_subscription_id (str): <p>The Add On subscription ID to retrieve information for.</p>

        Raises:
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_addon_subscription_request.GetAddonSubscriptionRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_addon_subscription_response.GetAddonSubscriptionResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_addon_subscription

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_addon_subscription.get_addon_subscription(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_addon_subscription

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_addon_subscription.get_addon_subscription(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAddonSubscription")
        )
        input_: capo_mailmanager.types.get_addon_subscription_request.GetAddonSubscriptionRequest = {
            "addon_subscription_id": addon_subscription_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_addon_subscription(
        self,
        *,
        addon_subscription_id: "capo_mailmanager.types.addon_subscription_id.AddonSubscriptionId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.delete_addon_subscription_response.DeleteAddonSubscriptionResponse":
        """<p>Deletes an Add On subscription.</p>

        Args:
            addon_subscription_id (str): <p>The Add On subscription ID to delete.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.delete_addon_subscription_request.DeleteAddonSubscriptionRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.delete_addon_subscription_response.DeleteAddonSubscriptionResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_addon_subscription

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_addon_subscription.delete_addon_subscription(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_addon_subscription

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_addon_subscription.delete_addon_subscription(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAddonSubscription")
        )
        input_: capo_mailmanager.types.delete_addon_subscription_request.DeleteAddonSubscriptionRequest = {
            "addon_subscription_id": addon_subscription_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_addon_subscriptions(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "capo_mailmanager.types.list_addon_subscriptions_response.ListAddonSubscriptionsResponse":
        """<p>Lists all Add On subscriptions in your account.</p>

        Args:
            next_token (str, optional): <p>If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results.</p>
            page_size (int, optional): <p>The maximum number of ingress endpoint resources that are returned per call. You can use NextToken to obtain further ingress endpoints. </p>

        Raises:
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_addon_subscriptions_request.ListAddonSubscriptionsRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_addon_subscriptions_response.ListAddonSubscriptionsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_addon_subscriptions

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_addon_subscriptions.list_addon_subscriptions(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_addon_subscriptions

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_addon_subscriptions.list_addon_subscriptions(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAddonSubscriptions")
        )
        input_: capo_mailmanager.types.list_addon_subscriptions_request.ListAddonSubscriptionsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_addon_subscriptions(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "Iterator[capo_mailmanager.types.addon_subscription.AddonSubscription]":
        _token = next_token
        while True:
            _response = self.list_addon_subscriptions(
                config_overrides=config_overrides,
                next_token=_token,
                page_size=page_size,
            )
            _page = _resolve_path(_response, ("addon_subscriptions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def create_address_list(
        self,
        *,
        address_list_name: "capo_mailmanager.types.address_list_name.AddressListName",
        config_overrides: Optional[MailManagerClientConfig] = None,
        client_token: Optional[
            "capo_mailmanager.types.idempotency_token.IdempotencyToken"
        ] = None,
        tags: Optional["capo_mailmanager.types.tag_list.TagList"] = None,
    ) -> (
        "capo_mailmanager.types.create_address_list_response.CreateAddressListResponse"
    ):
        """<p>Creates a new address list.</p>

        Args:
            client_token (str, optional): <p>A unique token that Amazon SES uses to recognize subsequent retries of the same request.</p>
            address_list_name (str): <p>A user-friendly name for the address list.</p>
            tags (list[capo_mailmanager.types.tag.Tag], optional): <p>The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.create_address_list_request.CreateAddressListRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.create_address_list_response.CreateAddressListResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_address_list.create_address_list(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_address_list.create_address_list(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAddressList")
        )
        input_: capo_mailmanager.types.create_address_list_request.CreateAddressListRequest = {
            "address_list_name": address_list_name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_address_list(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_address_list_response.GetAddressListResponse":
        """<p>Fetch attributes of an address list.</p>

        Args:
            address_list_id (str): <p>The identifier of an existing address list resource to be retrieved.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_address_list_request.GetAddressListRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_address_list_response.GetAddressListResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_address_list.get_address_list(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_address_list.get_address_list(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAddressList")
        )
        input_: capo_mailmanager.types.get_address_list_request.GetAddressListRequest = {
            "address_list_id": address_list_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_address_list(
        self,
        *,
        address_list_id: "capo_mailmanager.types.address_list_id.AddressListId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> (
        "capo_mailmanager.types.delete_address_list_response.DeleteAddressListResponse"
    ):
        """<p>Deletes an address list.</p>

        Args:
            address_list_id (str): <p>The identifier of an existing address list resource to delete.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.delete_address_list_request.DeleteAddressListRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.delete_address_list_response.DeleteAddressListResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_address_list.delete_address_list(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_address_list

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_address_list.delete_address_list(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAddressList")
        )
        input_: capo_mailmanager.types.delete_address_list_request.DeleteAddressListRequest = {
            "address_list_id": address_list_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_address_lists(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "capo_mailmanager.types.list_address_lists_response.ListAddressListsResponse":
        """<p>Lists address lists for this account.</p>

        Args:
            next_token (str, optional): <p>If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results.</p>
            page_size (int, optional): <p>The maximum number of address list resources that are returned per call. You can use NextToken to retrieve the next page of address lists.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_address_lists_request.ListAddressListsRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_address_lists_response.ListAddressListsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_address_lists

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_address_lists.list_address_lists(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_address_lists

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_address_lists.list_address_lists(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAddressLists")
        )
        input_: capo_mailmanager.types.list_address_lists_request.ListAddressListsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_address_lists(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "Iterator[capo_mailmanager.types.address_list.AddressList]":
        _token = next_token
        while True:
            _response = self.list_address_lists(
                config_overrides=config_overrides,
                next_token=_token,
                page_size=page_size,
            )
            _page = _resolve_path(_response, ("address_lists",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def create_archive(
        self,
        *,
        archive_name: "capo_mailmanager.types.archive_name_string.ArchiveNameString",
        config_overrides: Optional[MailManagerClientConfig] = None,
        client_token: Optional[
            "capo_mailmanager.types.idempotency_token.IdempotencyToken"
        ] = None,
        retention: Optional[
            "capo_mailmanager.types.archive_retention.ArchiveRetention"
        ] = None,
        kms_key_arn: Optional["capo_mailmanager.types.kms_key_arn.KmsKeyArn"] = None,
        tags: Optional["capo_mailmanager.types.tag_list.TagList"] = None,
    ) -> "capo_mailmanager.types.create_archive_response.CreateArchiveResponse":
        """<p>Creates a new email archive resource for storing and retaining emails.</p>

        Args:
            client_token (str, optional): <p>A unique token Amazon SES uses to recognize retries of this request.</p>
            archive_name (str): <p>A unique name for the new archive.</p>
            retention (capo_mailmanager.types.archive_retention.ArchiveRetention, optional): <p>The period for retaining emails in the archive before automatic deletion.</p>
            kms_key_arn (str, optional): <p>The Amazon Resource Name (ARN) of the KMS key for encrypting emails in the archive.</p>
            tags (list[capo_mailmanager.types.tag.Tag], optional): <p>The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.create_archive_request.CreateArchiveRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.create_archive_response.CreateArchiveResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_archive

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_archive.create_archive(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_archive

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_archive.create_archive(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateArchive")
        )
        input_: capo_mailmanager.types.create_archive_request.CreateArchiveRequest = {
            "archive_name": archive_name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if retention is not None:
            input_["retention"] = retention
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_archive(
        self,
        *,
        archive_id: "capo_mailmanager.types.archive_id_string.ArchiveIdString",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_archive_response.GetArchiveResponse":
        """<p>Retrieves the full details and current state of a specified email archive.</p>

        Args:
            archive_id (str): <p>The identifier of the archive to retrieve.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_archive_request.GetArchiveRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_archive_response.GetArchiveResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_archive.get_archive(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_archive.get_archive(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetArchive")
        )
        input_: capo_mailmanager.types.get_archive_request.GetArchiveRequest = {
            "archive_id": archive_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_archive(
        self,
        *,
        archive_id: "capo_mailmanager.types.archive_id_string.ArchiveIdString",
        config_overrides: Optional[MailManagerClientConfig] = None,
        archive_name: Optional[
            "capo_mailmanager.types.archive_name_string.ArchiveNameString"
        ] = None,
        retention: Optional[
            "capo_mailmanager.types.archive_retention.ArchiveRetention"
        ] = None,
    ) -> "capo_mailmanager.types.update_archive_response.UpdateArchiveResponse":
        """<p>Updates the attributes of an existing email archive.</p>

        Args:
            archive_id (str): <p>The identifier of the archive to update.</p>
            archive_name (str, optional): <p>A new, unique name for the archive.</p>
            retention (capo_mailmanager.types.archive_retention.ArchiveRetention, optional): <p>A new retention period for emails in the archive.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.update_archive_request.UpdateArchiveRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.update_archive_response.UpdateArchiveResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_archive

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_archive.update_archive(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_archive

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_archive.update_archive(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateArchive")
        )
        input_: capo_mailmanager.types.update_archive_request.UpdateArchiveRequest = {
            "archive_id": archive_id
        }
        if archive_name is not None:
            input_["archive_name"] = archive_name
        if retention is not None:
            input_["retention"] = retention

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_archive(
        self,
        *,
        archive_id: "capo_mailmanager.types.archive_id_string.ArchiveIdString",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.delete_archive_response.DeleteArchiveResponse":
        """<p>Initiates deletion of an email archive. This changes the archive state to pending deletion. In this state, no new emails can be added, and existing archived emails become inaccessible (search, export, download). The archive and all of its contents will be permanently deleted 30 days after entering the pending deletion state, regardless of the configured retention period. </p>

        Args:
            archive_id (str): <p>The identifier of the archive to delete.</p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.delete_archive_request.DeleteArchiveRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.delete_archive_response.DeleteArchiveResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_archive

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_archive.delete_archive(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_archive

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_archive.delete_archive(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteArchive")
        )
        input_: capo_mailmanager.types.delete_archive_request.DeleteArchiveRequest = {
            "archive_id": archive_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_archives(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "capo_mailmanager.types.list_archives_response.ListArchivesResponse":
        """<p>Returns a list of all email archives in your account.</p>

        Args:
            next_token (str, optional): <p>If NextToken is returned, there are more results available. The value of NextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. </p>
            page_size (int, optional): <p>The maximum number of archives that are returned per call. You can use NextToken to obtain further pages of archives. </p>

        Raises:
            capo_mailmanager.errors.access_denied_exception.AccessDeniedException: <p>Occurs when a user is denied access to a specific resource or action.</p>
            capo_mailmanager.errors.throttling_exception.ThrottlingException: <p>Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_archives_request.ListArchivesRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_archives_response.ListArchivesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_archives

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_archives.list_archives(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_archives

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_archives.list_archives(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListArchives")
        )
        input_: capo_mailmanager.types.list_archives_request.ListArchivesRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_archives(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "Iterator[capo_mailmanager.types.archive.Archive]":
        _token = next_token
        while True:
            _response = self.list_archives(
                config_overrides=config_overrides,
                next_token=_token,
                page_size=page_size,
            )
            _page = _resolve_path(_response, ("archives",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def create_ingress_point(
        self,
        *,
        ingress_point_name: "capo_mailmanager.types.ingress_point_name.IngressPointName",
        type: "capo_mailmanager.types.ingress_point_type.IngressPointType",
        rule_set_id: "capo_mailmanager.types.rule_set_id.RuleSetId",
        traffic_policy_id: "capo_mailmanager.types.traffic_policy_id.TrafficPolicyId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        client_token: Optional[
            "capo_mailmanager.types.idempotency_token.IdempotencyToken"
        ] = None,
        ingress_point_configuration: Optional[
            "capo_mailmanager.types.ingress_point_configuration.IngressPointConfiguration"
        ] = None,
        network_configuration: Optional[
            "capo_mailmanager.types.network_configuration.NetworkConfiguration"
        ] = None,
        tls_policy: Optional["capo_mailmanager.types.tls_policy.TlsPolicy"] = None,
        tags: Optional["capo_mailmanager.types.tag_list.TagList"] = None,
    ) -> "capo_mailmanager.types.create_ingress_point_response.CreateIngressPointResponse":
        """<p>Provision a new ingress endpoint resource.</p>

        Args:
            client_token (str, optional): <p>A unique token that Amazon SES uses to recognize subsequent retries of the same request.</p>
            ingress_point_name (str): <p>A user friendly name for an ingress endpoint resource.</p>
            type (capo_mailmanager.types.ingress_point_type.IngressPointType): <p>The type of the ingress endpoint to create.</p>
            rule_set_id (str): <p>The identifier of an existing rule set that you attach to an ingress endpoint resource.</p>
            traffic_policy_id (str): <p>The identifier of an existing traffic policy that you attach to an ingress endpoint resource.</p>
            ingress_point_configuration (capo_mailmanager.types.ingress_point_configuration.IngressPointConfiguration, optional): <p>If you choose an Authenticated ingress endpoint, you must configure either an SMTP password or a secret ARN.</p>
            network_configuration (capo_mailmanager.types.network_configuration.NetworkConfiguration, optional): <p>Specifies the network configuration for the ingress point. This allows you to create an IPv4-only, Dual-Stack, or PrivateLink type of ingress point. If not specified, the default network type is IPv4-only. </p>
            tls_policy (capo_mailmanager.types.tls_policy.TlsPolicy, optional): <p>The Transport Layer Security (TLS) policy for the ingress point. The FIPS value is only valid in US and Canada regions.</p>
            tags (list[capo_mailmanager.types.tag.Tag], optional): <p>The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create Open IngressPoint

            >>> client.create_ingress_point(ingress_point_name='ingressPointName', type='OPEN', rule_set_id='rs-12345', traffic_policy_id='tp-12345', tags=[{'Key': 'key', 'Value': 'value'}])
            Create Auth IngressPoint with Password

            >>> client.create_ingress_point(ingress_point_name='ingressPointName', type='AUTH', rule_set_id='rs-12345', traffic_policy_id='tp-12345', ingress_point_configuration={'SmtpPassword': 'smtpPassword'}, tags=[{'Key': 'key', 'Value': 'value'}])
            Create Auth IngressPoint with SecretsManager Secret

            >>> client.create_ingress_point(ingress_point_name='ingressPointName', type='AUTH', rule_set_id='rs-12345', traffic_policy_id='tp-12345', ingress_point_configuration={'SecretArn': 'arn:aws:secretsmanager:us-west-2:123456789012:secret:abcde'}, tags=[{'Key': 'key', 'Value': 'value'}])
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.create_ingress_point_request.CreateIngressPointRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.create_ingress_point_response.CreateIngressPointResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_ingress_point

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_ingress_point.create_ingress_point(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_ingress_point

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_ingress_point.create_ingress_point(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mailmanager.types.create_ingress_point_request.CreateIngressPointRequest",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.create_ingress_point_request

            return (
                capo_mailmanager.types.create_ingress_point_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateIngressPoint", redact_input=_redact_input),
        )
        input_: capo_mailmanager.types.create_ingress_point_request.CreateIngressPointRequest = {
            "ingress_point_name": ingress_point_name,
            "type": type,
            "rule_set_id": rule_set_id,
            "traffic_policy_id": traffic_policy_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if ingress_point_configuration is not None:
            input_["ingress_point_configuration"] = ingress_point_configuration
        if network_configuration is not None:
            input_["network_configuration"] = network_configuration
        if tls_policy is not None:
            input_["tls_policy"] = tls_policy
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_ingress_point(
        self,
        *,
        ingress_point_id: "capo_mailmanager.types.ingress_point_id.IngressPointId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        include_trust_store_contents: Optional[
            "capo_mailmanager.types.trust_store_response_option.TrustStoreResponseOption"
        ] = None,
    ) -> "capo_mailmanager.types.get_ingress_point_response.GetIngressPointResponse":
        """<p>Fetch ingress endpoint resource attributes.</p>

        Args:
            ingress_point_id (str): <p>The identifier of an ingress endpoint.</p>
            include_trust_store_contents (capo_mailmanager.types.trust_store_response_option.TrustStoreResponseOption, optional): <p>Whether to include the trust store contents in the response. Use INCLUDE to retrieve trust store certificate and CRL contents.</p>

        Raises:
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get Open IngressPoint

            >>> client.get_ingress_point(ingress_point_id='inp-12345')
            Get Auth IngressPoint

            >>> client.get_ingress_point(ingress_point_id='inp-12345')
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_ingress_point_request.GetIngressPointRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_ingress_point_response.GetIngressPointResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_ingress_point

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_ingress_point.get_ingress_point(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_ingress_point

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_ingress_point.get_ingress_point(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mailmanager.types.get_ingress_point_response.GetIngressPointResponse",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.get_ingress_point_response

            return capo_mailmanager.types.get_ingress_point_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetIngressPoint", redact_output=_redact_output),
        )
        input_: capo_mailmanager.types.get_ingress_point_request.GetIngressPointRequest = {
            "ingress_point_id": ingress_point_id
        }
        if include_trust_store_contents is not None:
            input_["include_trust_store_contents"] = include_trust_store_contents

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_ingress_point(
        self,
        *,
        ingress_point_id: "capo_mailmanager.types.ingress_point_id.IngressPointId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        ingress_point_name: Optional[
            "capo_mailmanager.types.ingress_point_name.IngressPointName"
        ] = None,
        status_to_update: Optional[
            "capo_mailmanager.types.ingress_point_status_to_update.IngressPointStatusToUpdate"
        ] = None,
        rule_set_id: Optional["capo_mailmanager.types.rule_set_id.RuleSetId"] = None,
        traffic_policy_id: Optional[
            "capo_mailmanager.types.traffic_policy_id.TrafficPolicyId"
        ] = None,
        ingress_point_configuration: Optional[
            "capo_mailmanager.types.ingress_point_configuration.IngressPointConfiguration"
        ] = None,
        tls_policy: Optional["capo_mailmanager.types.tls_policy.TlsPolicy"] = None,
    ) -> "capo_mailmanager.types.update_ingress_point_response.UpdateIngressPointResponse":
        """<p>Update attributes of a provisioned ingress endpoint resource.</p>

        Args:
            ingress_point_id (str): <p>The identifier for the ingress endpoint you want to update.</p>
            ingress_point_name (str, optional): <p>A user friendly name for the ingress endpoint resource.</p>
            status_to_update (capo_mailmanager.types.ingress_point_status_to_update.IngressPointStatusToUpdate, optional): <p>The update status of an ingress endpoint.</p>
            rule_set_id (str, optional): <p>The identifier of an existing rule set that you attach to an ingress endpoint resource.</p>
            traffic_policy_id (str, optional): <p>The identifier of an existing traffic policy that you attach to an ingress endpoint resource.</p>
            ingress_point_configuration (capo_mailmanager.types.ingress_point_configuration.IngressPointConfiguration, optional): <p>If you choose an Authenticated ingress endpoint, you must configure either an SMTP password or a secret ARN.</p>
            tls_policy (capo_mailmanager.types.tls_policy.TlsPolicy, optional): <p>The Transport Layer Security (TLS) policy for the ingress point. Valid values are REQUIRED, OPTIONAL. Only ingress endpoints using REQUIRED or OPTIONAL as TlsPolicy can be updated.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update Open/Auth IngressPoint with new Name

            >>> client.update_ingress_point(ingress_point_id='inp-12345', ingress_point_name='ingressPointNewName')
            Update Open/Auth IngressPoint with new RuleSetId / TrafficPolicyId

            >>> client.update_ingress_point(ingress_point_id='inp-12345', rule_set_id='rs-12345', traffic_policy_id='tp-12345')
            Update Auth IngressPoint with new SmtpPassword

            >>> client.update_ingress_point(ingress_point_id='inp-12345', ingress_point_configuration={'SmtpPassword': 'newSmtpPassword'})
            Update Auth IngressPoint with new SecretArn

            >>> client.update_ingress_point(ingress_point_id='inp-12345', ingress_point_configuration={'SecretArn': 'arn:aws:secretsmanager:us-west-2:123456789012:secret:abcde'})
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.update_ingress_point_request.UpdateIngressPointRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.update_ingress_point_response.UpdateIngressPointResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_ingress_point

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_ingress_point.update_ingress_point(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_ingress_point

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_ingress_point.update_ingress_point(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mailmanager.types.update_ingress_point_request.UpdateIngressPointRequest",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.update_ingress_point_request

            return (
                capo_mailmanager.types.update_ingress_point_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateIngressPoint", redact_input=_redact_input),
        )
        input_: capo_mailmanager.types.update_ingress_point_request.UpdateIngressPointRequest = {
            "ingress_point_id": ingress_point_id
        }
        if ingress_point_name is not None:
            input_["ingress_point_name"] = ingress_point_name
        if status_to_update is not None:
            input_["status_to_update"] = status_to_update
        if rule_set_id is not None:
            input_["rule_set_id"] = rule_set_id
        if traffic_policy_id is not None:
            input_["traffic_policy_id"] = traffic_policy_id
        if ingress_point_configuration is not None:
            input_["ingress_point_configuration"] = ingress_point_configuration
        if tls_policy is not None:
            input_["tls_policy"] = tls_policy

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_ingress_point(
        self,
        *,
        ingress_point_id: "capo_mailmanager.types.ingress_point_id.IngressPointId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.delete_ingress_point_response.DeleteIngressPointResponse":
        """<p>Delete an ingress endpoint resource.</p>

        Args:
            ingress_point_id (str): <p>The identifier of the ingress endpoint resource that you want to delete.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete IngressPoint

            >>> client.delete_ingress_point(ingress_point_id='inp-12345')
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.delete_ingress_point_request.DeleteIngressPointRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.delete_ingress_point_response.DeleteIngressPointResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_ingress_point

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_ingress_point.delete_ingress_point(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_ingress_point

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_ingress_point.delete_ingress_point(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteIngressPoint")
        )
        input_: capo_mailmanager.types.delete_ingress_point_request.DeleteIngressPointRequest = {
            "ingress_point_id": ingress_point_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_ingress_points(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
    ) -> (
        "capo_mailmanager.types.list_ingress_points_response.ListIngressPointsResponse"
    ):
        """<p>List all ingress endpoint resources.</p>

        Args:
            page_size (int, optional): <p>The maximum number of ingress endpoint resources that are returned per call. You can use NextToken to obtain further ingress endpoints.</p>
            next_token (str, optional): <p>If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results.</p>

        Raises:
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List IngressPoints

            >>> client.list_ingress_points()
            List IngressPoints with PageSize

            >>> client.list_ingress_points(page_size=10)
            List IngressPoints with NextToken

            >>> client.list_ingress_points(next_token='nextToken')
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_ingress_points_request.ListIngressPointsRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_ingress_points_response.ListIngressPointsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_ingress_points

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_ingress_points.list_ingress_points(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_ingress_points

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_ingress_points.list_ingress_points(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListIngressPoints")
        )
        input_: capo_mailmanager.types.list_ingress_points_request.ListIngressPointsRequest = {}
        if page_size is not None:
            input_["page_size"] = page_size
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_ingress_points(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "Iterator[capo_mailmanager.types.ingress_point.IngressPoint]":
        _token = next_token
        while True:
            _response = self.list_ingress_points(
                config_overrides=config_overrides,
                page_size=page_size,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("ingress_points",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def create_relay(
        self,
        *,
        relay_name: "capo_mailmanager.types.relay_name.RelayName",
        server_name: "capo_mailmanager.types.relay_server_name.RelayServerName",
        server_port: "capo_mailmanager.types.relay_server_port.RelayServerPort",
        authentication: "capo_mailmanager.types.relay_authentication.RelayAuthentication",
        config_overrides: Optional[MailManagerClientConfig] = None,
        client_token: Optional[
            "capo_mailmanager.types.idempotency_token.IdempotencyToken"
        ] = None,
        tags: Optional["capo_mailmanager.types.tag_list.TagList"] = None,
    ) -> "capo_mailmanager.types.create_relay_response.CreateRelayResponse":
        """<p>Creates a relay resource which can be used in rules to relay incoming emails to defined relay destinations. </p>

        Args:
            client_token (str, optional): <p>A unique token that Amazon SES uses to recognize subsequent retries of the same request.</p>
            relay_name (str): <p>The unique name of the relay resource.</p>
            server_name (str): <p>The destination relay server address.</p>
            server_port (int): <p>The destination relay server port.</p>
            authentication (capo_mailmanager.types.relay_authentication.RelayAuthentication): <p>Authentication for the relay destination server—specify the secretARN where the SMTP credentials are stored.</p>
            tags (list[capo_mailmanager.types.tag.Tag], optional): <p>The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.create_relay_request.CreateRelayRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.create_relay_response.CreateRelayResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_relay

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_relay.create_relay(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_relay

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_relay.create_relay(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateRelay")
        )
        input_: capo_mailmanager.types.create_relay_request.CreateRelayRequest = {
            "relay_name": relay_name,
            "server_name": server_name,
            "server_port": server_port,
            "authentication": authentication,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_relay(
        self,
        *,
        relay_id: "capo_mailmanager.types.relay_id.RelayId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_relay_response.GetRelayResponse":
        """<p>Fetch the relay resource and it's attributes.</p>

        Args:
            relay_id (str): <p>A unique relay identifier.</p>

        Raises:
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_relay_request.GetRelayRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_relay_response.GetRelayResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_relay

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_relay.get_relay(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_relay

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_relay.get_relay(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRelay")
        )
        input_: capo_mailmanager.types.get_relay_request.GetRelayRequest = {
            "relay_id": relay_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_relay(
        self,
        *,
        relay_id: "capo_mailmanager.types.relay_id.RelayId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        relay_name: Optional["capo_mailmanager.types.relay_name.RelayName"] = None,
        server_name: Optional[
            "capo_mailmanager.types.relay_server_name.RelayServerName"
        ] = None,
        server_port: Optional[
            "capo_mailmanager.types.relay_server_port.RelayServerPort"
        ] = None,
        authentication: Optional[
            "capo_mailmanager.types.relay_authentication.RelayAuthentication"
        ] = None,
    ) -> "capo_mailmanager.types.update_relay_response.UpdateRelayResponse":
        """<p>Updates the attributes of an existing relay resource.</p>

        Args:
            relay_id (str): <p>The unique relay identifier.</p>
            relay_name (str, optional): <p>The name of the relay resource.</p>
            server_name (str, optional): <p>The destination relay server address.</p>
            server_port (int, optional): <p>The destination relay server port.</p>
            authentication (capo_mailmanager.types.relay_authentication.RelayAuthentication, optional): <p>Authentication for the relay destination server—specify the secretARN where the SMTP credentials are stored.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.update_relay_request.UpdateRelayRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.update_relay_response.UpdateRelayResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_relay

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_relay.update_relay(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_relay

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_relay.update_relay(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateRelay")
        )
        input_: capo_mailmanager.types.update_relay_request.UpdateRelayRequest = {
            "relay_id": relay_id
        }
        if relay_name is not None:
            input_["relay_name"] = relay_name
        if server_name is not None:
            input_["server_name"] = server_name
        if server_port is not None:
            input_["server_port"] = server_port
        if authentication is not None:
            input_["authentication"] = authentication

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_relay(
        self,
        *,
        relay_id: "capo_mailmanager.types.relay_id.RelayId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.delete_relay_response.DeleteRelayResponse":
        """<p>Deletes an existing relay resource.</p>

        Args:
            relay_id (str): <p>The unique relay identifier.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.delete_relay_request.DeleteRelayRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.delete_relay_response.DeleteRelayResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_relay

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_relay.delete_relay(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_relay

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_relay.delete_relay(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRelay")
        )
        input_: capo_mailmanager.types.delete_relay_request.DeleteRelayRequest = {
            "relay_id": relay_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_relays(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        page_size: Optional[int] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_mailmanager.types.list_relays_response.ListRelaysResponse":
        """<p>Lists all the existing relay resources.</p>

        Args:
            page_size (int, optional): <p>The number of relays to be returned in one request.</p>
            next_token (str, optional): <p>If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results.</p>

        Raises:
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_relays_request.ListRelaysRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_relays_response.ListRelaysResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_relays

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_relays.list_relays(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_relays

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_relays.list_relays(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRelays")
        )
        input_: capo_mailmanager.types.list_relays_request.ListRelaysRequest = {}
        if page_size is not None:
            input_["page_size"] = page_size
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_relays(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        page_size: Optional[int] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "Iterator[capo_mailmanager.types.relay.Relay]":
        _token = next_token
        while True:
            _response = self.list_relays(
                config_overrides=config_overrides,
                page_size=page_size,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("relays",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def create_rule_set(
        self,
        *,
        rule_set_name: "capo_mailmanager.types.rule_set_name.RuleSetName",
        rules: "capo_mailmanager.types.rules.Rules",
        config_overrides: Optional[MailManagerClientConfig] = None,
        client_token: Optional[
            "capo_mailmanager.types.idempotency_token.IdempotencyToken"
        ] = None,
        tags: Optional["capo_mailmanager.types.tag_list.TagList"] = None,
    ) -> "capo_mailmanager.types.create_rule_set_response.CreateRuleSetResponse":
        """<p>Provision a new rule set.</p>

        Args:
            client_token (str, optional): <p>A unique token that Amazon SES uses to recognize subsequent retries of the same request.</p>
            rule_set_name (str): <p>A user-friendly name for the rule set.</p>
            rules (list[capo_mailmanager.types.rule.Rule]): <p>Conditional rules that are evaluated for determining actions on email.</p>
            tags (list[capo_mailmanager.types.tag.Tag], optional): <p>The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.create_rule_set_request.CreateRuleSetRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.create_rule_set_response.CreateRuleSetResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_rule_set

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_rule_set.create_rule_set(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_rule_set

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_rule_set.create_rule_set(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mailmanager.types.create_rule_set_request.CreateRuleSetRequest",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.create_rule_set_request

            return capo_mailmanager.types.create_rule_set_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateRuleSet", redact_input=_redact_input),
        )
        input_: capo_mailmanager.types.create_rule_set_request.CreateRuleSetRequest = {
            "rule_set_name": rule_set_name,
            "rules": rules,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_rule_set(
        self,
        *,
        rule_set_id: "capo_mailmanager.types.rule_set_id.RuleSetId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_rule_set_response.GetRuleSetResponse":
        """<p>Fetch attributes of a rule set.</p>

        Args:
            rule_set_id (str): <p>The identifier of an existing rule set to be retrieved.</p>

        Raises:
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_rule_set_request.GetRuleSetRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_rule_set_response.GetRuleSetResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_rule_set

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_rule_set.get_rule_set(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_rule_set

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_rule_set.get_rule_set(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_mailmanager.types.get_rule_set_response.GetRuleSetResponse",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.get_rule_set_response

            return capo_mailmanager.types.get_rule_set_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetRuleSet", redact_output=_redact_output),
        )
        input_: capo_mailmanager.types.get_rule_set_request.GetRuleSetRequest = {
            "rule_set_id": rule_set_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_rule_set(
        self,
        *,
        rule_set_id: "capo_mailmanager.types.rule_set_id.RuleSetId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        rule_set_name: Optional[
            "capo_mailmanager.types.rule_set_name.RuleSetName"
        ] = None,
        rules: Optional["capo_mailmanager.types.rules.Rules"] = None,
    ) -> "capo_mailmanager.types.update_rule_set_response.UpdateRuleSetResponse":
        """<p>Update attributes of an already provisioned rule set.</p>

        Args:
            rule_set_id (str): <p>The identifier of a rule set you want to update.</p>
            rule_set_name (str, optional): <p>A user-friendly name for the rule set resource.</p>
            rules (list[capo_mailmanager.types.rule.Rule], optional): <p>A new set of rules to replace the current rules of the rule set—these rules will override all the rules of the rule set.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.update_rule_set_request.UpdateRuleSetRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.update_rule_set_response.UpdateRuleSetResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_rule_set

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_rule_set.update_rule_set(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_rule_set

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_rule_set.update_rule_set(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_mailmanager.types.update_rule_set_request.UpdateRuleSetRequest",
        ) -> dict[str, Any]:
            import capo_mailmanager.types.update_rule_set_request

            return capo_mailmanager.types.update_rule_set_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateRuleSet", redact_input=_redact_input),
        )
        input_: capo_mailmanager.types.update_rule_set_request.UpdateRuleSetRequest = {
            "rule_set_id": rule_set_id
        }
        if rule_set_name is not None:
            input_["rule_set_name"] = rule_set_name
        if rules is not None:
            input_["rules"] = rules

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_rule_set(
        self,
        *,
        rule_set_id: "capo_mailmanager.types.rule_set_id.RuleSetId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.delete_rule_set_response.DeleteRuleSetResponse":
        """<p>Delete a rule set.</p>

        Args:
            rule_set_id (str): <p>The identifier of an existing rule set resource to delete.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.delete_rule_set_request.DeleteRuleSetRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.delete_rule_set_response.DeleteRuleSetResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_rule_set

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_rule_set.delete_rule_set(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_rule_set

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_rule_set.delete_rule_set(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRuleSet")
        )
        input_: capo_mailmanager.types.delete_rule_set_request.DeleteRuleSetRequest = {
            "rule_set_id": rule_set_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_rule_sets(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        filter: Optional["capo_mailmanager.types.rule_set_filter.RuleSetFilter"] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "capo_mailmanager.types.list_rule_sets_response.ListRuleSetsResponse":
        """<p>List rule sets for this account.</p>

        Args:
            filter (dict[capo_mailmanager.types.rule_set_filter_key.RuleSetFilterKey, str], optional): <p>The filters to apply to the list. Each key is a filter name and each value is a filter value. The only supported key is <code>CONTAINS_ACTION_TYPE</code>. For example, the key <code>CONTAINS_ACTION_TYPE</code> with the value <code>REPLY</code> returns only the rule sets that contain at least one Reply action.</p>
            next_token (str, optional): <p>If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results.</p>
            page_size (int, optional): <p>The maximum number of rule set resources that are returned per call. You can use NextToken to obtain further rule sets.</p>

        Raises:
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_rule_sets_request.ListRuleSetsRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_rule_sets_response.ListRuleSetsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_rule_sets

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_rule_sets.list_rule_sets(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_rule_sets

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_rule_sets.list_rule_sets(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRuleSets")
        )
        input_: capo_mailmanager.types.list_rule_sets_request.ListRuleSetsRequest = {}
        if filter is not None:
            input_["filter"] = filter
        if next_token is not None:
            input_["next_token"] = next_token
        if page_size is not None:
            input_["page_size"] = page_size

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_rule_sets(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        filter: Optional["capo_mailmanager.types.rule_set_filter.RuleSetFilter"] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
    ) -> "Iterator[capo_mailmanager.types.rule_set.RuleSet]":
        _token = next_token
        while True:
            _response = self.list_rule_sets(
                config_overrides=config_overrides,
                filter=filter,
                next_token=_token,
                page_size=page_size,
            )
            _page = _resolve_path(_response, ("rule_sets",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def create_traffic_policy(
        self,
        *,
        traffic_policy_name: "capo_mailmanager.types.traffic_policy_name.TrafficPolicyName",
        policy_statements: "capo_mailmanager.types.policy_statement_list.PolicyStatementList",
        default_action: "capo_mailmanager.types.accept_action.AcceptAction",
        config_overrides: Optional[MailManagerClientConfig] = None,
        client_token: Optional[
            "capo_mailmanager.types.idempotency_token.IdempotencyToken"
        ] = None,
        max_message_size_bytes: Optional[
            "capo_mailmanager.types.max_message_size_bytes.MaxMessageSizeBytes"
        ] = None,
        tags: Optional["capo_mailmanager.types.tag_list.TagList"] = None,
    ) -> "capo_mailmanager.types.create_traffic_policy_response.CreateTrafficPolicyResponse":
        """<p>Provision a new traffic policy resource.</p>

        Args:
            client_token (str, optional): <p>A unique token that Amazon SES uses to recognize subsequent retries of the same request.</p>
            traffic_policy_name (str): <p>A user-friendly name for the traffic policy resource.</p>
            policy_statements (list[capo_mailmanager.types.policy_statement.PolicyStatement]): <p>Conditional statements for filtering email traffic.</p>
            default_action (capo_mailmanager.types.accept_action.AcceptAction): <p>Default action instructs the traﬃc policy to either Allow or Deny (block) messages that fall outside of (or not addressed by) the conditions of your policy statements</p>
            max_message_size_bytes (int, optional): <p>The maximum message size in bytes of email which is allowed in by this traffic policy—anything larger will be blocked.</p>
            tags (list[capo_mailmanager.types.tag.Tag], optional): <p>The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Occurs when an operation exceeds a predefined service quota or limit.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create TrafficPolicy

            >>> client.create_traffic_policy(traffic_policy_name='trafficPolicyName', policy_statements=[{'Conditions': [{'IpExpression': {'Evaluate': {'Attribute': 'SENDER_IP'}, 'Operator': 'CIDR_MATCHES', 'Values': ['0.0.0.0/12']}}], 'Action': 'ALLOW'}], default_action='DENY')
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.create_traffic_policy_request.CreateTrafficPolicyRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.create_traffic_policy_response.CreateTrafficPolicyResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_traffic_policy

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.create_traffic_policy.create_traffic_policy(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_traffic_policy

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.create_traffic_policy.create_traffic_policy(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTrafficPolicy")
        )
        input_: capo_mailmanager.types.create_traffic_policy_request.CreateTrafficPolicyRequest = {
            "traffic_policy_name": traffic_policy_name,
            "policy_statements": policy_statements,
            "default_action": default_action,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if max_message_size_bytes is not None:
            input_["max_message_size_bytes"] = max_message_size_bytes
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_traffic_policy(
        self,
        *,
        traffic_policy_id: "capo_mailmanager.types.traffic_policy_id.TrafficPolicyId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.get_traffic_policy_response.GetTrafficPolicyResponse":
        """<p>Fetch attributes of a traffic policy resource.</p>

        Args:
            traffic_policy_id (str): <p>The identifier of the traffic policy resource.</p>

        Raises:
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get TrafficPolicy

            >>> client.get_traffic_policy(traffic_policy_id='tp-12345')
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.get_traffic_policy_request.GetTrafficPolicyRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.get_traffic_policy_response.GetTrafficPolicyResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_traffic_policy

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.get_traffic_policy.get_traffic_policy(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_traffic_policy

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.get_traffic_policy.get_traffic_policy(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTrafficPolicy")
        )
        input_: capo_mailmanager.types.get_traffic_policy_request.GetTrafficPolicyRequest = {
            "traffic_policy_id": traffic_policy_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_traffic_policy(
        self,
        *,
        traffic_policy_id: "capo_mailmanager.types.traffic_policy_id.TrafficPolicyId",
        config_overrides: Optional[MailManagerClientConfig] = None,
        traffic_policy_name: Optional[
            "capo_mailmanager.types.traffic_policy_name.TrafficPolicyName"
        ] = None,
        policy_statements: Optional[
            "capo_mailmanager.types.policy_statement_list.PolicyStatementList"
        ] = None,
        default_action: Optional[
            "capo_mailmanager.types.accept_action.AcceptAction"
        ] = None,
        max_message_size_bytes: Optional[
            "capo_mailmanager.types.max_message_size_bytes.MaxMessageSizeBytes"
        ] = None,
    ) -> "capo_mailmanager.types.update_traffic_policy_response.UpdateTrafficPolicyResponse":
        """<p>Update attributes of an already provisioned traffic policy resource.</p>

        Args:
            traffic_policy_id (str): <p>The identifier of the traffic policy that you want to update.</p>
            traffic_policy_name (str, optional): <p>A user-friendly name for the traffic policy resource.</p>
            policy_statements (list[capo_mailmanager.types.policy_statement.PolicyStatement], optional): <p>The list of conditions to be updated for filtering email traffic.</p>
            default_action (capo_mailmanager.types.accept_action.AcceptAction, optional): <p>Default action instructs the traﬃc policy to either Allow or Deny (block) messages that fall outside of (or not addressed by) the conditions of your policy statements</p>
            max_message_size_bytes (int, optional): <p>The maximum message size in bytes of email which is allowed in by this traffic policy—anything larger will be blocked.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update TrafficPolicy with new Name

            >>> client.update_traffic_policy(traffic_policy_id='tp-12345', traffic_policy_name='trafficPolicyNewName')
            Update TrafficPolicy with new PolicyStatements

            >>> client.update_traffic_policy(traffic_policy_id='tp-12345', policy_statements=[{'Conditions': [{'StringExpression': {'Evaluate': {'Attribute': 'RECIPIENT'}, 'Operator': 'EQUALS', 'Values': ['example@amazon.com', 'example@gmail.com']}}], 'Action': 'ALLOW'}])
            Update TrafficPolicy with new DefaultAction

            >>> client.update_traffic_policy(traffic_policy_id='tp-12345', default_action='ALLOW')
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.update_traffic_policy_request.UpdateTrafficPolicyRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.update_traffic_policy_response.UpdateTrafficPolicyResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_traffic_policy

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.update_traffic_policy.update_traffic_policy(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_traffic_policy

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.update_traffic_policy.update_traffic_policy(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTrafficPolicy")
        )
        input_: capo_mailmanager.types.update_traffic_policy_request.UpdateTrafficPolicyRequest = {
            "traffic_policy_id": traffic_policy_id
        }
        if traffic_policy_name is not None:
            input_["traffic_policy_name"] = traffic_policy_name
        if policy_statements is not None:
            input_["policy_statements"] = policy_statements
        if default_action is not None:
            input_["default_action"] = default_action
        if max_message_size_bytes is not None:
            input_["max_message_size_bytes"] = max_message_size_bytes

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_traffic_policy(
        self,
        *,
        traffic_policy_id: "capo_mailmanager.types.traffic_policy_id.TrafficPolicyId",
        config_overrides: Optional[MailManagerClientConfig] = None,
    ) -> "capo_mailmanager.types.delete_traffic_policy_response.DeleteTrafficPolicyResponse":
        """<p>Delete a traffic policy resource.</p>

        Args:
            traffic_policy_id (str): <p>The identifier of the traffic policy that you want to delete.</p>

        Raises:
            capo_mailmanager.errors.conflict_exception.ConflictException: <p>The request configuration has conflicts. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.resource_not_found_exception.ResourceNotFoundException: <p>Occurs when a requested resource is not found.</p>
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete TrafficPolicy

            >>> client.delete_traffic_policy(traffic_policy_id='tp-12345')
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.delete_traffic_policy_request.DeleteTrafficPolicyRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.delete_traffic_policy_response.DeleteTrafficPolicyResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_traffic_policy

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.delete_traffic_policy.delete_traffic_policy(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_traffic_policy

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.delete_traffic_policy.delete_traffic_policy(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTrafficPolicy")
        )
        input_: capo_mailmanager.types.delete_traffic_policy_request.DeleteTrafficPolicyRequest = {
            "traffic_policy_id": traffic_policy_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_traffic_policies(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_mailmanager.types.list_traffic_policies_response.ListTrafficPoliciesResponse":
        """<p>List traffic policy resources.</p>

        Args:
            page_size (int, optional): <p>The maximum number of traffic policy resources that are returned per call. You can use NextToken to obtain further traffic policies.</p>
            next_token (str, optional): <p>If you received a pagination token from a previous call to this API, you can provide it here to continue paginating through the next page of results.</p>

        Raises:
            capo_mailmanager.errors.validation_exception.ValidationException: <p>The request validation has failed. For details, see the accompanying error message.</p>
            capo_mailmanager.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List TrafficPolicies

            >>> client.list_traffic_policies()
            List TrafficPolicies with PageSize

            >>> client.list_traffic_policies(page_size=10)
            List TrafficPolicies with NextToken

            >>> client.list_traffic_policies(next_token='nextToken')
        """

        def _handler(
            req: "OperationRequest[capo_mailmanager.types.list_traffic_policies_request.ListTrafficPoliciesRequest]",
        ) -> OperationResponse[
            "capo_mailmanager.types.list_traffic_policies_response.ListTrafficPoliciesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_traffic_policies

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.aws_json1_0.list_traffic_policies.list_traffic_policies(
                        req.options, req.input
                    )
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_traffic_policies

                output, http_response = (
                    capo_mailmanager._operations.mail_manager_svc.rpcv2_cbor.list_traffic_policies.list_traffic_policies(
                        req.options, req.input
                    )
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTrafficPolicies")
        )
        input_: capo_mailmanager.types.list_traffic_policies_request.ListTrafficPoliciesRequest = {}
        if page_size is not None:
            input_["page_size"] = page_size
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def iter_list_traffic_policies(
        self,
        *,
        config_overrides: Optional[MailManagerClientConfig] = None,
        page_size: Optional["capo_mailmanager.types.page_size.PageSize"] = None,
        next_token: Optional[
            "capo_mailmanager.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "Iterator[capo_mailmanager.types.traffic_policy.TrafficPolicy]":
        _token = next_token
        while True:
            _response = self.list_traffic_policies(
                config_overrides=config_overrides,
                page_size=page_size,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("traffic_policies",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any):
        self._client.close()
