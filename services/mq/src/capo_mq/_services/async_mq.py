"""Generated from Smithy shape ``com.amazonaws.mq#mq``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_mq._auth._signers
import capo_mq._auth._sigv4
from capo_mq._auth._identity import Credentials
from capo_mq._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_mq._auth._zapros_handler import AuthMiddleware
from capo_mq._pagination import resolve_path as _resolve_path
from capo_mq._services._aws_config import aaws_config
from capo_mq._services._pipeline import (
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
    import capo_mq.types.__boolean
    import capo_mq.types.__integer
    import capo_mq.types.__list_of__string
    import capo_mq.types.__list_of_user
    import capo_mq.types.__map_of__string
    import capo_mq.types.__string
    import capo_mq.types.authentication_strategy
    import capo_mq.types.broker_storage_type
    import capo_mq.types.broker_summary
    import capo_mq.types.configuration_id
    import capo_mq.types.create_broker_request
    import capo_mq.types.create_broker_response
    import capo_mq.types.create_configuration_request
    import capo_mq.types.create_configuration_response
    import capo_mq.types.create_tags_request
    import capo_mq.types.create_user_request
    import capo_mq.types.create_user_response
    import capo_mq.types.data_replication_mode
    import capo_mq.types.delete_broker_request
    import capo_mq.types.delete_broker_response
    import capo_mq.types.delete_configuration_request
    import capo_mq.types.delete_configuration_response
    import capo_mq.types.delete_tags_request
    import capo_mq.types.delete_user_request
    import capo_mq.types.delete_user_response
    import capo_mq.types.deployment_mode
    import capo_mq.types.describe_broker_engine_types_request
    import capo_mq.types.describe_broker_engine_types_response
    import capo_mq.types.describe_broker_instance_options_request
    import capo_mq.types.describe_broker_instance_options_response
    import capo_mq.types.describe_broker_request
    import capo_mq.types.describe_broker_response
    import capo_mq.types.describe_configuration_request
    import capo_mq.types.describe_configuration_response
    import capo_mq.types.describe_configuration_revision_request
    import capo_mq.types.describe_configuration_revision_response
    import capo_mq.types.describe_shared_resources_request
    import capo_mq.types.describe_shared_resources_response
    import capo_mq.types.describe_user_request
    import capo_mq.types.describe_user_response
    import capo_mq.types.encryption_options
    import capo_mq.types.engine_type
    import capo_mq.types.ldap_server_metadata_input
    import capo_mq.types.list_brokers_request
    import capo_mq.types.list_brokers_response
    import capo_mq.types.list_configuration_revisions_request
    import capo_mq.types.list_configuration_revisions_response
    import capo_mq.types.list_configurations_request
    import capo_mq.types.list_configurations_response
    import capo_mq.types.list_tags_request
    import capo_mq.types.list_tags_response
    import capo_mq.types.list_users_request
    import capo_mq.types.list_users_response
    import capo_mq.types.logs
    import capo_mq.types.max_results
    import capo_mq.types.promote_mode
    import capo_mq.types.promote_request
    import capo_mq.types.promote_response
    import capo_mq.types.reboot_broker_request
    import capo_mq.types.reboot_broker_response
    import capo_mq.types.shared_resource
    import capo_mq.types.update_broker_request
    import capo_mq.types.update_broker_response
    import capo_mq.types.update_configuration_request
    import capo_mq.types.update_configuration_response
    import capo_mq.types.update_user_request
    import capo_mq.types.update_user_response
    import capo_mq.types.weekly_start_time


class AsyncmqClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncmqClient:
    """A client for the ``mq`` service.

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
        self._config = AsyncmqClientConfig(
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
        config_overrides: Optional[AsyncmqClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncmqClientConfig = config_overrides or {}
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

    async def create_broker(
        self,
        *,
        config_overrides: Optional[AsyncmqClientConfig] = None,
        authentication_strategy: Optional[
            "capo_mq.types.authentication_strategy.AuthenticationStrategy"
        ] = None,
        auto_minor_version_upgrade: Optional[
            "capo_mq.types.__boolean.__boolean"
        ] = None,
        broker_name: Optional["capo_mq.types.__string.__string"] = None,
        configuration: Optional[
            "capo_mq.types.configuration_id.ConfigurationId"
        ] = None,
        creator_request_id: Optional["capo_mq.types.__string.__string"] = None,
        deployment_mode: Optional[
            "capo_mq.types.deployment_mode.DeploymentMode"
        ] = None,
        encryption_options: Optional[
            "capo_mq.types.encryption_options.EncryptionOptions"
        ] = None,
        engine_type: Optional["capo_mq.types.engine_type.EngineType"] = None,
        engine_version: Optional["capo_mq.types.__string.__string"] = None,
        host_instance_type: Optional["capo_mq.types.__string.__string"] = None,
        ldap_server_metadata: Optional[
            "capo_mq.types.ldap_server_metadata_input.LdapServerMetadataInput"
        ] = None,
        logs: Optional["capo_mq.types.logs.Logs"] = None,
        maintenance_window_start_time: Optional[
            "capo_mq.types.weekly_start_time.WeeklyStartTime"
        ] = None,
        publicly_accessible: Optional["capo_mq.types.__boolean.__boolean"] = None,
        security_groups: Optional[
            "capo_mq.types.__list_of__string.__listOf__string"
        ] = None,
        storage_size: Optional["capo_mq.types.__integer.__integer"] = None,
        storage_type: Optional[
            "capo_mq.types.broker_storage_type.BrokerStorageType"
        ] = None,
        subnet_ids: Optional["capo_mq.types.__list_of__string.__listOf__string"] = None,
        tags: Optional["capo_mq.types.__map_of__string.__mapOf__string"] = None,
        users: Optional["capo_mq.types.__list_of_user.__listOfUser"] = None,
        data_replication_mode: Optional[
            "capo_mq.types.data_replication_mode.DataReplicationMode"
        ] = None,
        data_replication_primary_broker_arn: Optional[
            "capo_mq.types.__string.__string"
        ] = None,
    ) -> "capo_mq.types.create_broker_response.CreateBrokerResponse":
        """<p>Creates a broker. Note: This API is asynchronous.</p> <p>To create a broker, you must either use the AmazonMQFullAccess IAM policy or include the following EC2 permissions in your IAM policy.</p> <ul><li><p>ec2:CreateNetworkInterface</p> <p>This permission is required to allow Amazon MQ to create an elastic network interface (ENI) on behalf of your account.</p></li> <li><p>ec2:CreateNetworkInterfacePermission</p> <p>This permission is required to attach the ENI to the broker instance.</p></li> <li><p>ec2:DeleteNetworkInterface</p></li> <li><p>ec2:DeleteNetworkInterfacePermission</p></li> <li><p>ec2:DetachNetworkInterface</p></li> <li><p>ec2:DescribeInternetGateways</p></li> <li><p>ec2:DescribeNetworkInterfaces</p></li> <li><p>ec2:DescribeNetworkInterfacePermissions</p></li> <li><p>ec2:DescribeRouteTables</p></li> <li><p>ec2:DescribeSecurityGroups</p></li> <li><p>ec2:DescribeSubnets</p></li> <li><p>ec2:DescribeVpcs</p></li></ul> <p>For more information, see <a href="https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/amazon-mq-setting-up.html#create-iam-user">Create an IAM User and Get Your Amazon Web Services Credentials</a> and <a href="https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/connecting-to-amazon-mq.html#never-modify-delete-elastic-network-interface">Never Modify or Delete the Amazon MQ Elastic Network Interface</a> in the <i>Amazon MQ Developer Guide</i>.</p>

        Args:
            authentication_strategy (capo_mq.types.authentication_strategy.AuthenticationStrategy, optional): <p>Optional. The authentication strategy used to secure the broker. The default is SIMPLE.</p>
            auto_minor_version_upgrade (bool, optional): <p>Enables automatic upgrades to new patch versions for brokers as new versions are released and supported by Amazon MQ. Automatic upgrades occur during the scheduled maintenance window or after a manual broker reboot. Set to true by default, if no value is specified.</p> <note><p>Must be set to true for ActiveMQ brokers version 5.18 and above and for RabbitMQ brokers version 3.13 and above.</p></note>
            broker_name (str, optional): <p>Required. The broker's name. This value must be unique in your Amazon Web Services account, 1-50 characters long, must contain only letters, numbers, dashes, and underscores, and must not contain white spaces, brackets, wildcard characters, or special characters.</p> <important><p>Do not add personally identifiable information (PII) or other confidential or sensitive information in broker names. Broker names are accessible to other Amazon Web Services services, including CloudWatch Logs. Broker names are not intended to be used for private or sensitive data.</p></important>
            configuration (capo_mq.types.configuration_id.ConfigurationId, optional): <p>A list of information about the configuration.</p>
            creator_request_id (str, optional): <p>The unique ID that the requester receives for the created broker. Amazon MQ passes your ID with the API action.</p> <note><p>We recommend using a Universally Unique Identifier (UUID) for the creatorRequestId. You may omit the creatorRequestId if your application doesn't require idempotency.</p></note>
            deployment_mode (capo_mq.types.deployment_mode.DeploymentMode, optional): <p>Required. The broker's deployment mode.</p>
            encryption_options (capo_mq.types.encryption_options.EncryptionOptions, optional): <p>Encryption options for the broker.</p>
            engine_type (capo_mq.types.engine_type.EngineType, optional): <p>Required. The type of broker engine. Currently, Amazon MQ supports ACTIVEMQ and RABBITMQ.</p>
            engine_version (str, optional): <p>The broker engine version. Defaults to the latest available version for the specified broker engine type. For more information, see the <a href="https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html">ActiveMQ version management</a> and the <a href="https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html">RabbitMQ version management</a> sections in the Amazon MQ Developer Guide.</p>
            host_instance_type (str, optional): <p>Required. The broker's instance type.</p>
            ldap_server_metadata (capo_mq.types.ldap_server_metadata_input.LdapServerMetadataInput, optional): <p>Optional. The metadata of the LDAP server used to authenticate and authorize connections to the broker. Does not apply to RabbitMQ brokers.</p>
            logs (capo_mq.types.logs.Logs, optional): <p>Enables Amazon CloudWatch logging for brokers.</p>
            maintenance_window_start_time (capo_mq.types.weekly_start_time.WeeklyStartTime, optional): <p>The parameters that determine the WeeklyStartTime.</p>
            publicly_accessible (bool, optional): <p>Enables connections from applications outside of the VPC that hosts the broker's subnets. Set to false by default, if no value is provided.</p>
            security_groups (list[str], optional): <p>The list of rules (1 minimum, 125 maximum) that authorize connections to brokers.</p>
            storage_size (int, optional): <p>The broker's storage size in GB.</p>
            storage_type (capo_mq.types.broker_storage_type.BrokerStorageType, optional): <p>The broker's storage type.</p>
            subnet_ids (list[str], optional): <p>The list of groups that define which subnets and IP ranges the broker can use from different Availability Zones. If you specify more than one subnet, the subnets must be in different Availability Zones. Amazon MQ will not be able to create VPC endpoints for your broker with multiple subnets in the same Availability Zone. A SINGLE_INSTANCE deployment requires one subnet (for example, the default subnet). An ACTIVE_STANDBY_MULTI_AZ Amazon MQ for ActiveMQ deployment requires two subnets. A CLUSTER_MULTI_AZ Amazon MQ for RabbitMQ deployment has no subnet requirements when deployed with public accessibility. Deployment without public accessibility requires at least one subnet.</p> <important><p>If you specify subnets in a <a href="https://docs.aws.amazon.com/vpc/latest/userguide/vpc-sharing.html">shared VPC</a> for a RabbitMQ broker, the associated VPC to which the specified subnets belong must be owned by your Amazon Web Services account. Amazon MQ will not be able to create VPC endpoints in VPCs that are not owned by your Amazon Web Services account.</p></important>
            tags (dict[str, str], optional): <p>Create tags when creating the broker.</p>
            users (list[capo_mq.types.user.User], optional): <p>The list of broker users (persons or applications) who can access queues and topics. For Amazon MQ for RabbitMQ brokers, an administrative user is required if using simple authentication and authorization. For brokers using OAuth2, this user is optional. When provided, one and only one administrative user is accepted and created when a broker is first provisioned. All subsequent broker users are created by making RabbitMQ API calls directly to brokers or via the RabbitMQ web console.</p>
            data_replication_mode (capo_mq.types.data_replication_mode.DataReplicationMode, optional): <p>Defines whether this broker is a part of a data replication pair.</p>
            data_replication_primary_broker_arn (str, optional): <p>The Amazon Resource Name (ARN) of the primary broker that is used to replicate data from in a data replication pair, and is applied to the replica broker. Must be set when dataReplicationMode is set to CRDR.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.conflict_exception.ConflictException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.unauthorized_exception.UnauthorizedException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.create_broker_request.CreateBrokerRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.create_broker_response.CreateBrokerResponse"
        ]:
            import capo_mq._operations.mq.create_broker

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.create_broker.async_create_broker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateBroker")
        )
        input_: capo_mq.types.create_broker_request.CreateBrokerRequest = {}
        if authentication_strategy is not None:
            input_["authentication_strategy"] = authentication_strategy
        if auto_minor_version_upgrade is not None:
            input_["auto_minor_version_upgrade"] = auto_minor_version_upgrade
        if broker_name is not None:
            input_["broker_name"] = broker_name
        if configuration is not None:
            input_["configuration"] = configuration
        if creator_request_id is None:
            creator_request_id = str(uuid.uuid4())
        input_["creator_request_id"] = creator_request_id
        if deployment_mode is not None:
            input_["deployment_mode"] = deployment_mode
        if encryption_options is not None:
            input_["encryption_options"] = encryption_options
        if engine_type is not None:
            input_["engine_type"] = engine_type
        if engine_version is not None:
            input_["engine_version"] = engine_version
        if host_instance_type is not None:
            input_["host_instance_type"] = host_instance_type
        if ldap_server_metadata is not None:
            input_["ldap_server_metadata"] = ldap_server_metadata
        if logs is not None:
            input_["logs"] = logs
        if maintenance_window_start_time is not None:
            input_["maintenance_window_start_time"] = maintenance_window_start_time
        if publicly_accessible is not None:
            input_["publicly_accessible"] = publicly_accessible
        if security_groups is not None:
            input_["security_groups"] = security_groups
        if storage_size is not None:
            input_["storage_size"] = storage_size
        if storage_type is not None:
            input_["storage_type"] = storage_type
        if subnet_ids is not None:
            input_["subnet_ids"] = subnet_ids
        if tags is not None:
            input_["tags"] = tags
        if users is not None:
            input_["users"] = users
        if data_replication_mode is not None:
            input_["data_replication_mode"] = data_replication_mode
        if data_replication_primary_broker_arn is not None:
            input_["data_replication_primary_broker_arn"] = (
                data_replication_primary_broker_arn
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_configuration(
        self,
        *,
        config_overrides: Optional[AsyncmqClientConfig] = None,
        authentication_strategy: Optional[
            "capo_mq.types.authentication_strategy.AuthenticationStrategy"
        ] = None,
        engine_type: Optional["capo_mq.types.engine_type.EngineType"] = None,
        engine_version: Optional["capo_mq.types.__string.__string"] = None,
        name: Optional["capo_mq.types.__string.__string"] = None,
        tags: Optional["capo_mq.types.__map_of__string.__mapOf__string"] = None,
    ) -> "capo_mq.types.create_configuration_response.CreateConfigurationResponse":
        """<p>Creates a new configuration for the specified configuration name. Amazon MQ uses the default configuration (the engine type and version).</p>

        Args:
            authentication_strategy (capo_mq.types.authentication_strategy.AuthenticationStrategy, optional): <p>Optional. The authentication strategy associated with the configuration. The default is SIMPLE.</p>
            engine_type (capo_mq.types.engine_type.EngineType, optional): <p>Required. The type of broker engine. Currently, Amazon MQ supports ACTIVEMQ and RABBITMQ.</p>
            engine_version (str, optional): <p>The broker engine version. Defaults to the latest available version for the specified broker engine type. For more information, see the <a href="https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html">ActiveMQ version management</a> and the <a href="https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html">RabbitMQ version management</a> sections in the Amazon MQ Developer Guide.</p>
            name (str, optional): <p>Required. The name of the configuration. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 1-150 characters long.</p>
            tags (dict[str, str], optional): <p>Create tags when creating the configuration.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.conflict_exception.ConflictException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.create_configuration_request.CreateConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.create_configuration_response.CreateConfigurationResponse"
        ]:
            import capo_mq._operations.mq.create_configuration

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.create_configuration.async_create_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateConfiguration")
        )
        input_: capo_mq.types.create_configuration_request.CreateConfigurationRequest = {}
        if authentication_strategy is not None:
            input_["authentication_strategy"] = authentication_strategy
        if engine_type is not None:
            input_["engine_type"] = engine_type
        if engine_version is not None:
            input_["engine_version"] = engine_version
        if name is not None:
            input_["name"] = name
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_tags(
        self,
        *,
        resource_arn: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        tags: Optional["capo_mq.types.__map_of__string.__mapOf__string"] = None,
    ) -> None:
        """<p>Add a tag to a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource tag.</p>
            tags (dict[str, str], optional): <p>The key-value pair for the resource tag.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.create_tags_request.CreateTagsRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_mq._operations.mq.create_tags

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.create_tags.async_create_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTags")
        )
        input_: capo_mq.types.create_tags_request.CreateTagsRequest = {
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

    async def create_user(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        username: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        console_access: Optional["capo_mq.types.__boolean.__boolean"] = None,
        groups: Optional["capo_mq.types.__list_of__string.__listOf__string"] = None,
        password: Optional["capo_mq.types.__string.__string"] = None,
        replication_user: Optional["capo_mq.types.__boolean.__boolean"] = None,
    ) -> "capo_mq.types.create_user_response.CreateUserResponse":
        """<p>Creates an ActiveMQ user.</p> <important><p>Do not add personally identifiable information (PII) or other confidential or sensitive information in broker usernames. Broker usernames are accessible to other Amazon Web Services services, including CloudWatch Logs. Broker usernames are not intended to be used for private or sensitive data.</p></important>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>
            console_access (bool, optional): <p>Enables access to the ActiveMQ Web Console for the ActiveMQ user.</p>
            groups (list[str], optional): <p>The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>
            password (str, optional): <p>Required. The password of the user. This value must be at least 12 characters long, must contain at least 4 unique characters, and must not contain commas, colons, or equal signs (,:=).</p>
            username (str): <p>The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>
            replication_user (bool, optional): <p>Defines if this user is intended for CRDR replication purposes.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.conflict_exception.ConflictException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.create_user_request.CreateUserRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.create_user_response.CreateUserResponse"
        ]:
            import capo_mq._operations.mq.create_user

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.create_user.async_create_user(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateUser")
        )
        input_: capo_mq.types.create_user_request.CreateUserRequest = {
            "broker_id": broker_id,
            "username": username,
        }
        if console_access is not None:
            input_["console_access"] = console_access
        if groups is not None:
            input_["groups"] = groups
        if password is not None:
            input_["password"] = password
        if replication_user is not None:
            input_["replication_user"] = replication_user

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_broker(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
    ) -> "capo_mq.types.delete_broker_response.DeleteBrokerResponse":
        """<p>Deletes a broker. Note: This API is asynchronous.</p>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.delete_broker_request.DeleteBrokerRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.delete_broker_response.DeleteBrokerResponse"
        ]:
            import capo_mq._operations.mq.delete_broker

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.delete_broker.async_delete_broker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBroker")
        )
        input_: capo_mq.types.delete_broker_request.DeleteBrokerRequest = {
            "broker_id": broker_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_configuration(
        self,
        *,
        configuration_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
    ) -> "capo_mq.types.delete_configuration_response.DeleteConfigurationResponse":
        """<p>Deletes the specified configuration.</p>

        Args:
            configuration_id (str): <p>The unique ID that Amazon MQ generates for the configuration.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.conflict_exception.ConflictException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.delete_configuration_request.DeleteConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.delete_configuration_response.DeleteConfigurationResponse"
        ]:
            import capo_mq._operations.mq.delete_configuration

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.delete_configuration.async_delete_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteConfiguration")
        )
        input_: capo_mq.types.delete_configuration_request.DeleteConfigurationRequest = {
            "configuration_id": configuration_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_tags(
        self,
        *,
        resource_arn: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        tag_keys: Optional["capo_mq.types.__list_of__string.__listOf__string"] = None,
    ) -> None:
        """<p>Removes a tag from a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource tag.</p>
            tag_keys (list[str], optional): <p>An array of tag keys to delete</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.delete_tags_request.DeleteTagsRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_mq._operations.mq.delete_tags

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.delete_tags.async_delete_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTags")
        )
        input_: capo_mq.types.delete_tags_request.DeleteTagsRequest = {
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

    async def delete_user(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        username: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
    ) -> "capo_mq.types.delete_user_response.DeleteUserResponse":
        """<p>Deletes an ActiveMQ user.</p>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>
            username (str): <p>The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.delete_user_request.DeleteUserRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.delete_user_response.DeleteUserResponse"
        ]:
            import capo_mq._operations.mq.delete_user

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.delete_user.async_delete_user(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteUser")
        )
        input_: capo_mq.types.delete_user_request.DeleteUserRequest = {
            "broker_id": broker_id,
            "username": username,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_broker(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
    ) -> "capo_mq.types.describe_broker_response.DescribeBrokerResponse":
        """<p>Returns information about the specified broker.</p>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.describe_broker_request.DescribeBrokerRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.describe_broker_response.DescribeBrokerResponse"
        ]:
            import capo_mq._operations.mq.describe_broker

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.describe_broker.async_describe_broker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeBroker")
        )
        input_: capo_mq.types.describe_broker_request.DescribeBrokerRequest = {
            "broker_id": broker_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_broker_engine_types(
        self,
        *,
        config_overrides: Optional[AsyncmqClientConfig] = None,
        engine_type: Optional["capo_mq.types.__string.__string"] = None,
        max_results: Optional["capo_mq.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "capo_mq.types.describe_broker_engine_types_response.DescribeBrokerEngineTypesResponse":
        """<p>Describe available engine types and versions.</p>

        Args:
            engine_type (str, optional): <p>Filter response by engine type.</p>
            max_results (int, optional): <p>The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100.</p>
            next_token (str, optional): <p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.describe_broker_engine_types_request.DescribeBrokerEngineTypesRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.describe_broker_engine_types_response.DescribeBrokerEngineTypesResponse"
        ]:
            import capo_mq._operations.mq.describe_broker_engine_types

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.describe_broker_engine_types.async_describe_broker_engine_types(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeBrokerEngineTypes")
        )
        input_: capo_mq.types.describe_broker_engine_types_request.DescribeBrokerEngineTypesRequest = {}
        if engine_type is not None:
            input_["engine_type"] = engine_type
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

    async def describe_broker_instance_options(
        self,
        *,
        config_overrides: Optional[AsyncmqClientConfig] = None,
        engine_type: Optional["capo_mq.types.__string.__string"] = None,
        host_instance_type: Optional["capo_mq.types.__string.__string"] = None,
        max_results: Optional["capo_mq.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mq.types.__string.__string"] = None,
        storage_type: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "capo_mq.types.describe_broker_instance_options_response.DescribeBrokerInstanceOptionsResponse":
        """<p>Describe available broker instance options.</p>

        Args:
            engine_type (str, optional): <p>Filter response by engine type.</p>
            host_instance_type (str, optional): <p>Filter response by host instance type.</p>
            max_results (int, optional): <p>The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100.</p>
            next_token (str, optional): <p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>
            storage_type (str, optional): <p>Filter response by storage type.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.describe_broker_instance_options_request.DescribeBrokerInstanceOptionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.describe_broker_instance_options_response.DescribeBrokerInstanceOptionsResponse"
        ]:
            import capo_mq._operations.mq.describe_broker_instance_options

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.describe_broker_instance_options.async_describe_broker_instance_options(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeBrokerInstanceOptions")
        )
        input_: capo_mq.types.describe_broker_instance_options_request.DescribeBrokerInstanceOptionsRequest = {}
        if engine_type is not None:
            input_["engine_type"] = engine_type
        if host_instance_type is not None:
            input_["host_instance_type"] = host_instance_type
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if storage_type is not None:
            input_["storage_type"] = storage_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_configuration(
        self,
        *,
        configuration_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
    ) -> "capo_mq.types.describe_configuration_response.DescribeConfigurationResponse":
        """<p>Returns information about the specified configuration.</p>

        Args:
            configuration_id (str): <p>The unique ID that Amazon MQ generates for the configuration.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.describe_configuration_request.DescribeConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.describe_configuration_response.DescribeConfigurationResponse"
        ]:
            import capo_mq._operations.mq.describe_configuration

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.describe_configuration.async_describe_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeConfiguration")
        )
        input_: capo_mq.types.describe_configuration_request.DescribeConfigurationRequest = {
            "configuration_id": configuration_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_configuration_revision(
        self,
        *,
        configuration_id: "capo_mq.types.__string.__string",
        configuration_revision: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
    ) -> "capo_mq.types.describe_configuration_revision_response.DescribeConfigurationRevisionResponse":
        """<p>Returns the specified configuration revision for the specified configuration.</p>

        Args:
            configuration_id (str): <p>The unique ID that Amazon MQ generates for the configuration.</p>
            configuration_revision (str): <p>The revision of the configuration.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.describe_configuration_revision_request.DescribeConfigurationRevisionRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.describe_configuration_revision_response.DescribeConfigurationRevisionResponse"
        ]:
            import capo_mq._operations.mq.describe_configuration_revision

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.describe_configuration_revision.async_describe_configuration_revision(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeConfigurationRevision")
        )
        input_: capo_mq.types.describe_configuration_revision_request.DescribeConfigurationRevisionRequest = {
            "configuration_id": configuration_id,
            "configuration_revision": configuration_revision,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_shared_resources(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        max_results: Optional["capo_mq.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "capo_mq.types.describe_shared_resources_response.DescribeSharedResourcesResponse":
        """<p>Returns the resources shared to a broker.</p>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>
            max_results (int, optional): <p>The maximum number of resources that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100.</p>
            next_token (str, optional): <p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.describe_shared_resources_request.DescribeSharedResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.describe_shared_resources_response.DescribeSharedResourcesResponse"
        ]:
            import capo_mq._operations.mq.describe_shared_resources

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.describe_shared_resources.async_describe_shared_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSharedResources")
        )
        input_: capo_mq.types.describe_shared_resources_request.DescribeSharedResourcesRequest = {
            "broker_id": broker_id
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

    async def iter_describe_shared_resources(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        max_results: Optional["capo_mq.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mq.types.shared_resource.SharedResource]":
        _token = next_token
        while True:
            _response = await self.describe_shared_resources(
                config_overrides=config_overrides,
                broker_id=broker_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("shared_resources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_user(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        username: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
    ) -> "capo_mq.types.describe_user_response.DescribeUserResponse":
        """<p>Returns information about an ActiveMQ user.</p>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>
            username (str): <p>The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.describe_user_request.DescribeUserRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.describe_user_response.DescribeUserResponse"
        ]:
            import capo_mq._operations.mq.describe_user

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.describe_user.async_describe_user(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeUser")
        )
        input_: capo_mq.types.describe_user_request.DescribeUserRequest = {
            "broker_id": broker_id,
            "username": username,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_brokers(
        self,
        *,
        config_overrides: Optional[AsyncmqClientConfig] = None,
        max_results: Optional["capo_mq.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "capo_mq.types.list_brokers_response.ListBrokersResponse":
        """<p>Returns a list of all brokers.</p>

        Args:
            max_results (int, optional): <p>The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100.</p>
            next_token (str, optional): <p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.list_brokers_request.ListBrokersRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.list_brokers_response.ListBrokersResponse"
        ]:
            import capo_mq._operations.mq.list_brokers

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.list_brokers.async_list_brokers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBrokers")
        )
        input_: capo_mq.types.list_brokers_request.ListBrokersRequest = {}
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

    async def iter_list_brokers(
        self,
        *,
        config_overrides: Optional[AsyncmqClientConfig] = None,
        max_results: Optional["capo_mq.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "AsyncIterator[capo_mq.types.broker_summary.BrokerSummary]":
        _token = next_token
        while True:
            _response = await self.list_brokers(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("broker_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_configuration_revisions(
        self,
        *,
        configuration_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        max_results: Optional["capo_mq.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "capo_mq.types.list_configuration_revisions_response.ListConfigurationRevisionsResponse":
        """<p>Returns a list of all revisions for the specified configuration.</p>

        Args:
            configuration_id (str): <p>The unique ID that Amazon MQ generates for the configuration.</p>
            max_results (int, optional): <p>The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100.</p>
            next_token (str, optional): <p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.list_configuration_revisions_request.ListConfigurationRevisionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.list_configuration_revisions_response.ListConfigurationRevisionsResponse"
        ]:
            import capo_mq._operations.mq.list_configuration_revisions

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.list_configuration_revisions.async_list_configuration_revisions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListConfigurationRevisions")
        )
        input_: capo_mq.types.list_configuration_revisions_request.ListConfigurationRevisionsRequest = {
            "configuration_id": configuration_id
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

    async def list_configurations(
        self,
        *,
        config_overrides: Optional[AsyncmqClientConfig] = None,
        max_results: Optional["capo_mq.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "capo_mq.types.list_configurations_response.ListConfigurationsResponse":
        """<p>Returns a list of all configurations.</p>

        Args:
            max_results (int, optional): <p>The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100.</p>
            next_token (str, optional): <p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.list_configurations_request.ListConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.list_configurations_response.ListConfigurationsResponse"
        ]:
            import capo_mq._operations.mq.list_configurations

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.list_configurations.async_list_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListConfigurations")
        )
        input_: capo_mq.types.list_configurations_request.ListConfigurationsRequest = {}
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

    async def list_tags(
        self,
        *,
        resource_arn: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
    ) -> "capo_mq.types.list_tags_response.ListTagsResponse":
        """<p>Lists tags for a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource tag.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.list_tags_request.ListTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.list_tags_response.ListTagsResponse"
        ]:
            import capo_mq._operations.mq.list_tags

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.list_tags.async_list_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTags")
        )
        input_: capo_mq.types.list_tags_request.ListTagsRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_users(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        max_results: Optional["capo_mq.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "capo_mq.types.list_users_response.ListUsersResponse":
        """<p>Returns a list of all ActiveMQ users.</p>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>
            max_results (int, optional): <p>The maximum number of brokers that Amazon MQ can return per page (20 by default). This value must be an integer from 5 to 100.</p>
            next_token (str, optional): <p>The token that specifies the next page of results Amazon MQ should return. To request the first page, leave nextToken empty.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.list_users_request.ListUsersRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.list_users_response.ListUsersResponse"
        ]:
            import capo_mq._operations.mq.list_users

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.list_users.async_list_users(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListUsers")
        )
        input_: capo_mq.types.list_users_request.ListUsersRequest = {
            "broker_id": broker_id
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

    async def promote(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        mode: Optional["capo_mq.types.promote_mode.PromoteMode"] = None,
    ) -> "capo_mq.types.promote_response.PromoteResponse":
        """<p>Promotes a data replication replica broker to the primary broker role.</p>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>
            mode (capo_mq.types.promote_mode.PromoteMode, optional): <p>The Promote mode requested. Note: Valid values for the parameter are SWITCHOVER, FAILOVER.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.promote_request.PromoteRequest]",
        ) -> AsyncOperationResponse["capo_mq.types.promote_response.PromoteResponse"]:
            import capo_mq._operations.mq.promote

            output, http_response = await capo_mq._operations.mq.promote.async_promote(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("Promote")
        )
        input_: capo_mq.types.promote_request.PromoteRequest = {"broker_id": broker_id}
        if mode is not None:
            input_["mode"] = mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reboot_broker(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
    ) -> "capo_mq.types.reboot_broker_response.RebootBrokerResponse":
        """<p>Reboots a broker. Note: This API is asynchronous.</p>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.reboot_broker_request.RebootBrokerRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.reboot_broker_response.RebootBrokerResponse"
        ]:
            import capo_mq._operations.mq.reboot_broker

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.reboot_broker.async_reboot_broker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RebootBroker")
        )
        input_: capo_mq.types.reboot_broker_request.RebootBrokerRequest = {
            "broker_id": broker_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_broker(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        authentication_strategy: Optional[
            "capo_mq.types.authentication_strategy.AuthenticationStrategy"
        ] = None,
        auto_minor_version_upgrade: Optional[
            "capo_mq.types.__boolean.__boolean"
        ] = None,
        configuration: Optional[
            "capo_mq.types.configuration_id.ConfigurationId"
        ] = None,
        engine_version: Optional["capo_mq.types.__string.__string"] = None,
        host_instance_type: Optional["capo_mq.types.__string.__string"] = None,
        ldap_server_metadata: Optional[
            "capo_mq.types.ldap_server_metadata_input.LdapServerMetadataInput"
        ] = None,
        logs: Optional["capo_mq.types.logs.Logs"] = None,
        maintenance_window_start_time: Optional[
            "capo_mq.types.weekly_start_time.WeeklyStartTime"
        ] = None,
        resource_share_arns: Optional[
            "capo_mq.types.__list_of__string.__listOf__string"
        ] = None,
        security_groups: Optional[
            "capo_mq.types.__list_of__string.__listOf__string"
        ] = None,
        storage_size: Optional["capo_mq.types.__integer.__integer"] = None,
        data_replication_mode: Optional[
            "capo_mq.types.data_replication_mode.DataReplicationMode"
        ] = None,
    ) -> "capo_mq.types.update_broker_response.UpdateBrokerResponse":
        """<p>Adds a pending configuration change to a broker.</p>

        Args:
            authentication_strategy (capo_mq.types.authentication_strategy.AuthenticationStrategy, optional): <p>Optional. The authentication strategy used to secure the broker. The default is SIMPLE.</p>
            auto_minor_version_upgrade (bool, optional): <p>Enables automatic upgrades to new patch versions for brokers as new versions are released and supported by Amazon MQ. Automatic upgrades occur during the scheduled maintenance window or after a manual broker reboot.</p> <note><p>Must be set to true for ActiveMQ brokers version 5.18 and above and for RabbitMQ brokers version 3.13 and above.</p></note>
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>
            configuration (capo_mq.types.configuration_id.ConfigurationId, optional): <p>A list of information about the configuration.</p>
            engine_version (str, optional): <p>The broker engine version. For more information, see the <a href="https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/activemq-version-management.html">ActiveMQ version management</a> and the <a href="https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/rabbitmq-version-management.html">RabbitMQ version management</a> sections in the Amazon MQ Developer Guide.</p> <note><p>When upgrading to ActiveMQ version 5.18 and above or RabbitMQ version 3.13 and above, you must have autoMinorVersionUpgrade set to true for the broker.</p></note>
            host_instance_type (str, optional): <p>The broker's host instance type to upgrade to. For a list of supported instance types, see <a href="https://docs.aws.amazon.com//amazon-mq/latest/developer-guide/broker.html#broker-instance-types">Broker instance types</a>.</p>
            ldap_server_metadata (capo_mq.types.ldap_server_metadata_input.LdapServerMetadataInput, optional): <p>Optional. The metadata of the LDAP server used to authenticate and authorize connections to the broker. Does not apply to RabbitMQ brokers.</p>
            logs (capo_mq.types.logs.Logs, optional): <p>Enables Amazon CloudWatch logging for brokers.</p>
            maintenance_window_start_time (capo_mq.types.weekly_start_time.WeeklyStartTime, optional): <p>The parameters that determine the WeeklyStartTime.</p>
            resource_share_arns (list[str], optional): <p>The list of resource shares to update on the broker</p>
            security_groups (list[str], optional): <p>The list of security groups (1 minimum, 5 maximum) that authorizes connections to brokers.</p>
            storage_size (int, optional): <p>The broker's storage size in GB.</p>
            data_replication_mode (capo_mq.types.data_replication_mode.DataReplicationMode, optional): <p>Defines whether this broker is a part of a data replication pair.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.conflict_exception.ConflictException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.update_broker_request.UpdateBrokerRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.update_broker_response.UpdateBrokerResponse"
        ]:
            import capo_mq._operations.mq.update_broker

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.update_broker.async_update_broker(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateBroker")
        )
        input_: capo_mq.types.update_broker_request.UpdateBrokerRequest = {
            "broker_id": broker_id
        }
        if authentication_strategy is not None:
            input_["authentication_strategy"] = authentication_strategy
        if auto_minor_version_upgrade is not None:
            input_["auto_minor_version_upgrade"] = auto_minor_version_upgrade
        if configuration is not None:
            input_["configuration"] = configuration
        if engine_version is not None:
            input_["engine_version"] = engine_version
        if host_instance_type is not None:
            input_["host_instance_type"] = host_instance_type
        if ldap_server_metadata is not None:
            input_["ldap_server_metadata"] = ldap_server_metadata
        if logs is not None:
            input_["logs"] = logs
        if maintenance_window_start_time is not None:
            input_["maintenance_window_start_time"] = maintenance_window_start_time
        if resource_share_arns is not None:
            input_["resource_share_arns"] = resource_share_arns
        if security_groups is not None:
            input_["security_groups"] = security_groups
        if storage_size is not None:
            input_["storage_size"] = storage_size
        if data_replication_mode is not None:
            input_["data_replication_mode"] = data_replication_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_configuration(
        self,
        *,
        configuration_id: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        data: Optional["capo_mq.types.__string.__string"] = None,
        description: Optional["capo_mq.types.__string.__string"] = None,
    ) -> "capo_mq.types.update_configuration_response.UpdateConfigurationResponse":
        """<p>Updates the specified configuration.</p>

        Args:
            configuration_id (str): <p>The unique ID that Amazon MQ generates for the configuration.</p>
            data (str, optional): <p>Amazon MQ for Active MQ: The base64-encoded XML configuration. Amazon MQ for RabbitMQ: the base64-encoded Cuttlefish configuration.</p>
            description (str, optional): <p>The description of the configuration.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.conflict_exception.ConflictException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.update_configuration_request.UpdateConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.update_configuration_response.UpdateConfigurationResponse"
        ]:
            import capo_mq._operations.mq.update_configuration

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.update_configuration.async_update_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateConfiguration")
        )
        input_: capo_mq.types.update_configuration_request.UpdateConfigurationRequest = {
            "configuration_id": configuration_id
        }
        if data is not None:
            input_["data"] = data
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_user(
        self,
        *,
        broker_id: "capo_mq.types.__string.__string",
        username: "capo_mq.types.__string.__string",
        config_overrides: Optional[AsyncmqClientConfig] = None,
        console_access: Optional["capo_mq.types.__boolean.__boolean"] = None,
        groups: Optional["capo_mq.types.__list_of__string.__listOf__string"] = None,
        password: Optional["capo_mq.types.__string.__string"] = None,
        replication_user: Optional["capo_mq.types.__boolean.__boolean"] = None,
    ) -> "capo_mq.types.update_user_response.UpdateUserResponse":
        """<p>Updates the information for an ActiveMQ user.</p>

        Args:
            broker_id (str): <p>The unique ID that Amazon MQ generates for the broker.</p>
            console_access (bool, optional): <p>Enables access to the the ActiveMQ Web Console for the ActiveMQ user.</p>
            groups (list[str], optional): <p>The list of groups (20 maximum) to which the ActiveMQ user belongs. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>
            password (str, optional): <p>The password of the user. This value must be at least 12 characters long, must contain at least 4 unique characters, and must not contain commas, colons, or equal signs (,:=).</p>
            username (str): <p>The username of the ActiveMQ user. This value can contain only alphanumeric characters, dashes, periods, underscores, and tildes (- . _ ~). This value must be 2-100 characters long.</p>
            replication_user (bool, optional): <p>Defines whether the user is intended for data replication.</p>

        Raises:
            capo_mq.errors.bad_request_exception.BadRequestException: <p>Returns information about an error.</p>
            capo_mq.errors.conflict_exception.ConflictException: <p>Returns information about an error.</p>
            capo_mq.errors.forbidden_exception.ForbiddenException: <p>Returns information about an error.</p>
            capo_mq.errors.internal_server_error_exception.InternalServerErrorException: <p>Returns information about an error.</p>
            capo_mq.errors.not_found_exception.NotFoundException: <p>Returns information about an error.</p>
            capo_mq.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_mq.types.update_user_request.UpdateUserRequest]",
        ) -> AsyncOperationResponse[
            "capo_mq.types.update_user_response.UpdateUserResponse"
        ]:
            import capo_mq._operations.mq.update_user

            (
                output,
                http_response,
            ) = await capo_mq._operations.mq.update_user.async_update_user(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateUser")
        )
        input_: capo_mq.types.update_user_request.UpdateUserRequest = {
            "broker_id": broker_id,
            "username": username,
        }
        if console_access is not None:
            input_["console_access"] = console_access
        if groups is not None:
            input_["groups"] = groups
        if password is not None:
            input_["password"] = password
        if replication_user is not None:
            input_["replication_user"] = replication_user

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
