from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Optional

import capo_credentialbroker_control._auth._signers
import capo_credentialbroker_control._auth._sigv4
from capo_credentialbroker_control._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.client_token
    import capo_credentialbroker_control.types.create_credential_provider_pool_request
    import capo_credentialbroker_control.types.create_credential_provider_pool_response
    import capo_credentialbroker_control.types.credential_provider_pool_identifier
    import capo_credentialbroker_control.types.credential_provider_pool_summary
    import capo_credentialbroker_control.types.delete_credential_provider_pool_request
    import capo_credentialbroker_control.types.delete_credential_provider_pool_response
    import capo_credentialbroker_control.types.encryption_configuration
    import capo_credentialbroker_control.types.get_credential_provider_pool_request
    import capo_credentialbroker_control.types.get_credential_provider_pool_response
    import capo_credentialbroker_control.types.identity_center_configuration
    import capo_credentialbroker_control.types.identity_center_update
    import capo_credentialbroker_control.types.list_credential_provider_pools_request
    import capo_credentialbroker_control.types.list_credential_provider_pools_response
    import capo_credentialbroker_control.types.name_filter
    import capo_credentialbroker_control.types.pagination_token
    import capo_credentialbroker_control.types.pool_name
    import capo_credentialbroker_control.types.tag_map
    import capo_credentialbroker_control.types.update_credential_provider_pool_request
    import capo_credentialbroker_control.types.update_credential_provider_pool_response
    from capo_credentialbroker_control._services.async_credential_broker_control import (
        AsyncCredentialBrokerControlClient,
        AsyncCredentialBrokerControlClientConfig,
    )
    from capo_credentialbroker_control._services.credential_broker_control import (
        CredentialBrokerControlClient,
        CredentialBrokerControlClientConfig,
    )


class CredentialProviderPool:
    def __init__(self, service: CredentialBrokerControlClient) -> None:
        self._service = service

    def create(
        self,
        *,
        name: "capo_credentialbroker_control.types.pool_name.PoolName",
        config_overrides: Optional[CredentialBrokerControlClientConfig] = None,
        client_token: Optional[
            "capo_credentialbroker_control.types.client_token.ClientToken"
        ] = None,
        encryption_configuration: Optional[
            "capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        identity_center_configuration: Optional[
            "capo_credentialbroker_control.types.identity_center_configuration.IdentityCenterConfiguration"
        ] = None,
        tags: Optional["capo_credentialbroker_control.types.tag_map.TagMap"] = None,
    ) -> "capo_credentialbroker_control.types.create_credential_provider_pool_response.CreateCredentialProviderPoolResponse":
        """<p>Creates a CredentialProviderPool. The customer provides the pool name; the service generates the pool id and ARN.</p> <p>Creation is asynchronous. The operation returns the pool with a transitional <code>status</code>, and the pool reaches <code>READY</code> or <code>FAILED</code> on its own; poll <code>GetCredentialProviderPool</code> to observe the transition.</p> <p>The encryption configuration you set here governs every credential provider in the pool: a provider encrypts the credentials it caches under the pool's configuration unless it overrides that with a customer managed key of its own. A provider that inherits follows the pool, so setting or changing the pool's key later moves those providers onto the new key, while a provider that set its own key is unaffected.</p> <p> <b>Required permissions:</b> this operation needs additional permissions depending on how you configure the pool. If you associate an IAM Identity Center instance, you also need <code>sso:CreateApplication</code>, <code>sso:PutApplicationAuthenticationMethod</code>, <code>sso:PutApplicationGrant</code>, and <code>sso:PutApplicationAssignmentConfiguration</code>. If you encrypt with a customer managed KMS key, you also need <code>kms:CreateGrant</code> and <code>kms:DescribeKey</code> on that key.</p>

        Args:
            name (str): <p>The name for the credential provider pool. Must be unique among the pools that currently exist in your account. You can change it later with UpdateCredentialProviderPool.</p>
            client_token (str, optional): <p>SDK auto-populates; enables safe retries.</p>
            encryption_configuration (capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration, optional): <p>How cached tokens are encrypted at rest for the providers in this pool. Omit to encrypt with a service-owned key. Each provider in the pool uses this configuration unless it overrides it with a customer managed key of its own.</p>
            identity_center_configuration (capo_credentialbroker_control.types.identity_center_configuration.IdentityCenterConfiguration, optional): <p>Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application.</p>
            tags (dict[str, str], optional): <p>Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using <code>serviceCode</code> and <code>quotaCode</code>, then retry.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_credentialbroker_control.types.create_credential_provider_pool_request.CreateCredentialProviderPoolRequest]",
        ) -> OperationResponse[
            "capo_credentialbroker_control.types.create_credential_provider_pool_response.CreateCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.create_credential_provider_pool

            output, http_response = (
                capo_credentialbroker_control._operations.aws_tessera_control_plane.create_credential_provider_pool.create_credential_provider_pool(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.create_credential_provider_pool_request.CreateCredentialProviderPoolRequest = {
            "name": name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if identity_center_configuration is not None:
            input_["identity_center_configuration"] = identity_center_configuration
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def read(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[CredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.get_credential_provider_pool_response.GetCredentialProviderPoolResponse":
        """<p>Retrieves a CredentialProviderPool by identifier. The response does not include the pool's tags; call <code>ListTagsForResource</code> for those.</p> <p>This is also the operation to poll while an asynchronous create, update, or delete settles: <code>status</code> reports the transition. Once a delete finishes the pool no longer exists, so this operation returns <code>ResourceNotFoundException</code> rather than a deleted status.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_credentialbroker_control.types.get_credential_provider_pool_request.GetCredentialProviderPoolRequest]",
        ) -> OperationResponse[
            "capo_credentialbroker_control.types.get_credential_provider_pool_response.GetCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.get_credential_provider_pool

            output, http_response = (
                capo_credentialbroker_control._operations.aws_tessera_control_plane.get_credential_provider_pool.get_credential_provider_pool(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.get_credential_provider_pool_request.GetCredentialProviderPoolRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[CredentialBrokerControlClientConfig] = None,
        name: Optional["capo_credentialbroker_control.types.pool_name.PoolName"] = None,
        encryption_configuration: Optional[
            "capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        identity_center_update: Optional[
            "capo_credentialbroker_control.types.identity_center_update.IdentityCenterUpdate"
        ] = None,
    ) -> "capo_credentialbroker_control.types.update_credential_provider_pool_response.UpdateCredentialProviderPoolResponse":
        """<p>Updates a CredentialProviderPool. Partial update, only provided fields are modified; omitted fields are left unchanged.</p> <p>The update is applied asynchronously and the operation is idempotent. The operation returns the pool with a transitional <code>status</code>; poll <code>GetCredentialProviderPool</code> to observe the transition.</p> <p> <b>Required permissions:</b> in addition to permission for this operation, the service performs these actions on your behalf, each only when the request calls for it: <code>sso:CreateApplication</code>, <code>sso:PutApplicationAuthenticationMethod</code>, <code>sso:PutApplicationGrant</code>, and <code>sso:PutApplicationAssignmentConfiguration</code> when the request associates an IAM Identity Center instance; <code>sso:DeleteApplication</code> when it disassociates one; and <code>kms:CreateGrant</code>, <code>kms:DescribeKey</code>, <code>kms:GenerateDataKeyWithoutPlaintext</code>, <code>kms:ReEncryptFrom</code>, <code>kms:ReEncryptTo</code>, <code>kms:Encrypt</code>, and <code>kms:Decrypt</code> when it sets or changes a customer managed KMS key, which re-encrypts the pool's stored credentials under that key.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
            name (str, optional): <p>Rename the pool. If provided, MUST be unique within the account; omitting leaves the name unchanged.</p>
            encryption_configuration (capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration, optional): <p>Changes how cached tokens are encrypted at rest for the providers in this pool. Use it to move between a customer managed key and a service-owned key, or to point at a different customer managed key. Omit to leave the current configuration unchanged. Providers that override the pool with a key of their own are unaffected.</p>
            identity_center_update (capo_credentialbroker_control.types.identity_center_update.IdentityCenterUpdate, optional): <p>Identity Center update action. Omit to preserve existing binding.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using <code>serviceCode</code> and <code>quotaCode</code>, then retry.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_credentialbroker_control.types.update_credential_provider_pool_request.UpdateCredentialProviderPoolRequest]",
        ) -> OperationResponse[
            "capo_credentialbroker_control.types.update_credential_provider_pool_response.UpdateCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.update_credential_provider_pool

            output, http_response = (
                capo_credentialbroker_control._operations.aws_tessera_control_plane.update_credential_provider_pool.update_credential_provider_pool(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.update_credential_provider_pool_request.UpdateCredentialProviderPoolRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }
        if name is not None:
            input_["name"] = name
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if identity_center_update is not None:
            input_["identity_center_update"] = identity_center_update

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[CredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.delete_credential_provider_pool_response.DeleteCredentialProviderPoolResponse":
        """<p>Deletes a CredentialProviderPool. Deletion is asynchronous; the pool transitions to DELETING.</p> <p>The operation is idempotent. Poll <code>GetCredentialProviderPool</code> until it returns a resource-not-found error to observe that deletion has finished.</p> <p> <b>Required permissions:</b> in addition to permission for this operation, the service performs <code>sso:DeleteApplication</code> on your behalf, but only when the pool is associated with an IAM Identity Center instance.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_credentialbroker_control.types.delete_credential_provider_pool_request.DeleteCredentialProviderPoolRequest]",
        ) -> OperationResponse[
            "capo_credentialbroker_control.types.delete_credential_provider_pool_response.DeleteCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.delete_credential_provider_pool

            output, http_response = (
                capo_credentialbroker_control._operations.aws_tessera_control_plane.delete_credential_provider_pool.delete_credential_provider_pool(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.delete_credential_provider_pool_request.DeleteCredentialProviderPoolRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list(
        self,
        *,
        config_overrides: Optional[CredentialBrokerControlClientConfig] = None,
        name_contains: Optional[
            "capo_credentialbroker_control.types.name_filter.NameFilter"
        ] = None,
        next_token: Optional[
            "capo_credentialbroker_control.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_credentialbroker_control.types.list_credential_provider_pools_response.ListCredentialProviderPoolsResponse":
        """<p>Lists the CredentialProviderPools in your account, optionally filtered by name substring. Each entry is a summary that omits the pool's encryption and IAM Identity Center configuration; call <code>GetCredentialProviderPool</code> for a single pool's full detail.</p>

        Args:
            name_contains (str, optional): <p>Return only pools whose name contains this substring. Matching is case-sensitive. Omit to return pools of any name.</p>
            next_token (str, optional): <p>Continues a previous <code>ListCredentialProviderPools</code> call. Set it to the <code>nextToken</code> the previous response returned, passed back unchanged. Valid only when you received a <code>nextToken</code>; there is no dedicated error for a token that is invalid or no longer current, so one is rejected as <code>ValidationException</code>.</p>
            max_results (int, optional): <p>The maximum number of pools to return in one page. The service might return fewer than the number you request even when more results are available, so check <code>nextToken</code> on every response rather than inferring from the number of items returned.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_credentialbroker_control.types.list_credential_provider_pools_request.ListCredentialProviderPoolsRequest]",
        ) -> OperationResponse[
            "capo_credentialbroker_control.types.list_credential_provider_pools_response.ListCredentialProviderPoolsResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.list_credential_provider_pools

            output, http_response = (
                capo_credentialbroker_control._operations.aws_tessera_control_plane.list_credential_provider_pools.list_credential_provider_pools(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListCredentialProviderPools")
        )
        input_: capo_credentialbroker_control.types.list_credential_provider_pools_request.ListCredentialProviderPoolsRequest = {}
        if name_contains is not None:
            input_["name_contains"] = name_contains
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncCredentialProviderPool:
    def __init__(self, service: AsyncCredentialBrokerControlClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        name: "capo_credentialbroker_control.types.pool_name.PoolName",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        client_token: Optional[
            "capo_credentialbroker_control.types.client_token.ClientToken"
        ] = None,
        encryption_configuration: Optional[
            "capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        identity_center_configuration: Optional[
            "capo_credentialbroker_control.types.identity_center_configuration.IdentityCenterConfiguration"
        ] = None,
        tags: Optional["capo_credentialbroker_control.types.tag_map.TagMap"] = None,
    ) -> "capo_credentialbroker_control.types.create_credential_provider_pool_response.CreateCredentialProviderPoolResponse":
        """<p>Creates a CredentialProviderPool. The customer provides the pool name; the service generates the pool id and ARN.</p> <p>Creation is asynchronous. The operation returns the pool with a transitional <code>status</code>, and the pool reaches <code>READY</code> or <code>FAILED</code> on its own; poll <code>GetCredentialProviderPool</code> to observe the transition.</p> <p>The encryption configuration you set here governs every credential provider in the pool: a provider encrypts the credentials it caches under the pool's configuration unless it overrides that with a customer managed key of its own. A provider that inherits follows the pool, so setting or changing the pool's key later moves those providers onto the new key, while a provider that set its own key is unaffected.</p> <p> <b>Required permissions:</b> this operation needs additional permissions depending on how you configure the pool. If you associate an IAM Identity Center instance, you also need <code>sso:CreateApplication</code>, <code>sso:PutApplicationAuthenticationMethod</code>, <code>sso:PutApplicationGrant</code>, and <code>sso:PutApplicationAssignmentConfiguration</code>. If you encrypt with a customer managed KMS key, you also need <code>kms:CreateGrant</code> and <code>kms:DescribeKey</code> on that key.</p>

        Args:
            name (str): <p>The name for the credential provider pool. Must be unique among the pools that currently exist in your account. You can change it later with UpdateCredentialProviderPool.</p>
            client_token (str, optional): <p>SDK auto-populates; enables safe retries.</p>
            encryption_configuration (capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration, optional): <p>How cached tokens are encrypted at rest for the providers in this pool. Omit to encrypt with a service-owned key. Each provider in the pool uses this configuration unless it overrides it with a customer managed key of its own.</p>
            identity_center_configuration (capo_credentialbroker_control.types.identity_center_configuration.IdentityCenterConfiguration, optional): <p>Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application.</p>
            tags (dict[str, str], optional): <p>Tags attached to a resource, as key-value pairs. Keys are unique within a resource and are case-sensitive. Use tags to categorize resources and to control access with tag-based IAM policies.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using <code>serviceCode</code> and <code>quotaCode</code>, then retry.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.create_credential_provider_pool_request.CreateCredentialProviderPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.create_credential_provider_pool_response.CreateCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.create_credential_provider_pool

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.create_credential_provider_pool.async_create_credential_provider_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.create_credential_provider_pool_request.CreateCredentialProviderPoolRequest = {
            "name": name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if identity_center_configuration is not None:
            input_["identity_center_configuration"] = identity_center_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def read(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.get_credential_provider_pool_response.GetCredentialProviderPoolResponse":
        """<p>Retrieves a CredentialProviderPool by identifier. The response does not include the pool's tags; call <code>ListTagsForResource</code> for those.</p> <p>This is also the operation to poll while an asynchronous create, update, or delete settles: <code>status</code> reports the transition. Once a delete finishes the pool no longer exists, so this operation returns <code>ResourceNotFoundException</code> rather than a deleted status.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.get_credential_provider_pool_request.GetCredentialProviderPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.get_credential_provider_pool_response.GetCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.get_credential_provider_pool

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.get_credential_provider_pool.async_get_credential_provider_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.get_credential_provider_pool_request.GetCredentialProviderPoolRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        name: Optional["capo_credentialbroker_control.types.pool_name.PoolName"] = None,
        encryption_configuration: Optional[
            "capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration"
        ] = None,
        identity_center_update: Optional[
            "capo_credentialbroker_control.types.identity_center_update.IdentityCenterUpdate"
        ] = None,
    ) -> "capo_credentialbroker_control.types.update_credential_provider_pool_response.UpdateCredentialProviderPoolResponse":
        """<p>Updates a CredentialProviderPool. Partial update, only provided fields are modified; omitted fields are left unchanged.</p> <p>The update is applied asynchronously and the operation is idempotent. The operation returns the pool with a transitional <code>status</code>; poll <code>GetCredentialProviderPool</code> to observe the transition.</p> <p> <b>Required permissions:</b> in addition to permission for this operation, the service performs these actions on your behalf, each only when the request calls for it: <code>sso:CreateApplication</code>, <code>sso:PutApplicationAuthenticationMethod</code>, <code>sso:PutApplicationGrant</code>, and <code>sso:PutApplicationAssignmentConfiguration</code> when the request associates an IAM Identity Center instance; <code>sso:DeleteApplication</code> when it disassociates one; and <code>kms:CreateGrant</code>, <code>kms:DescribeKey</code>, <code>kms:GenerateDataKeyWithoutPlaintext</code>, <code>kms:ReEncryptFrom</code>, <code>kms:ReEncryptTo</code>, <code>kms:Encrypt</code>, and <code>kms:Decrypt</code> when it sets or changes a customer managed KMS key, which re-encrypts the pool's stored credentials under that key.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>
            name (str, optional): <p>Rename the pool. If provided, MUST be unique within the account; omitting leaves the name unchanged.</p>
            encryption_configuration (capo_credentialbroker_control.types.encryption_configuration.EncryptionConfiguration, optional): <p>Changes how cached tokens are encrypted at rest for the providers in this pool. Use it to move between a customer managed key and a service-owned key, or to point at a different customer managed key. Omit to leave the current configuration unchanged. Providers that override the pool with a key of their own are unaffected.</p>
            identity_center_update (capo_credentialbroker_control.types.identity_center_update.IdentityCenterUpdate, optional): <p>Identity Center update action. Omit to preserve existing binding.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota, so it was rejected and nothing was created or changed. Delete resources that are no longer needed, or request a quota increase in Service Quotas using <code>serviceCode</code> and <code>quotaCode</code>, then retry.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.update_credential_provider_pool_request.UpdateCredentialProviderPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.update_credential_provider_pool_response.UpdateCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.update_credential_provider_pool

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.update_credential_provider_pool.async_update_credential_provider_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.update_credential_provider_pool_request.UpdateCredentialProviderPoolRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }
        if name is not None:
            input_["name"] = name
        if encryption_configuration is not None:
            input_["encryption_configuration"] = encryption_configuration
        if identity_center_update is not None:
            input_["identity_center_update"] = identity_center_update

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete(
        self,
        *,
        credential_provider_pool_identifier: "capo_credentialbroker_control.types.credential_provider_pool_identifier.CredentialProviderPoolIdentifier",
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
    ) -> "capo_credentialbroker_control.types.delete_credential_provider_pool_response.DeleteCredentialProviderPoolResponse":
        """<p>Deletes a CredentialProviderPool. Deletion is asynchronous; the pool transitions to DELETING.</p> <p>The operation is idempotent. Poll <code>GetCredentialProviderPool</code> until it returns a resource-not-found error to observe that deletion has finished.</p> <p> <b>Required permissions:</b> in addition to permission for this operation, the service performs <code>sso:DeleteApplication</code> on your behalf, but only when the pool is associated with an IAM Identity Center instance.</p>

        Args:
            credential_provider_pool_identifier (str): <p>Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Nothing was changed. Depending on <code>reason</code>, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.delete_credential_provider_pool_request.DeleteCredentialProviderPoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.delete_credential_provider_pool_response.DeleteCredentialProviderPoolResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.delete_credential_provider_pool

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.delete_credential_provider_pool.async_delete_credential_provider_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteCredentialProviderPool")
        )
        input_: capo_credentialbroker_control.types.delete_credential_provider_pool_request.DeleteCredentialProviderPoolRequest = {
            "credential_provider_pool_identifier": credential_provider_pool_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list(
        self,
        *,
        config_overrides: Optional[AsyncCredentialBrokerControlClientConfig] = None,
        name_contains: Optional[
            "capo_credentialbroker_control.types.name_filter.NameFilter"
        ] = None,
        next_token: Optional[
            "capo_credentialbroker_control.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[int] = None,
    ) -> "capo_credentialbroker_control.types.list_credential_provider_pools_response.ListCredentialProviderPoolsResponse":
        """<p>Lists the CredentialProviderPools in your account, optionally filtered by name substring. Each entry is a summary that omits the pool's encryption and IAM Identity Center configuration; call <code>GetCredentialProviderPool</code> for a single pool's full detail.</p>

        Args:
            name_contains (str, optional): <p>Return only pools whose name contains this substring. Matching is case-sensitive. Omit to return pools of any name.</p>
            next_token (str, optional): <p>Continues a previous <code>ListCredentialProviderPools</code> call. Set it to the <code>nextToken</code> the previous response returned, passed back unchanged. Valid only when you received a <code>nextToken</code>; there is no dedicated error for a token that is invalid or no longer current, so one is rejected as <code>ValidationException</code>.</p>
            max_results (int, optional): <p>The maximum number of pools to return in one page. The service might return fewer than the number you request even when more results are available, so check <code>nextToken</code> on every response rather than inferring from the number of items returned.</p>

        Raises:
            capo_credentialbroker_control.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the request, or a resource the request depends on refused access. <code>reason</code> distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.</p>
            capo_credentialbroker_control.errors.internal_server_exception.InternalServerException: <p>The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.</p>
            capo_credentialbroker_control.errors.throttling_exception.ThrottlingException: <p>The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring <code>retryAfterSeconds</code> when it is present.</p>
            capo_credentialbroker_control.errors.validation_exception.ValidationException: <p>The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use <code>reason</code> to branch in code and <code>message</code> for the human-readable detail of which field or combination of fields was at fault.</p>
            capo_credentialbroker_control.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_credentialbroker_control.types.list_credential_provider_pools_request.ListCredentialProviderPoolsRequest]",
        ) -> AsyncOperationResponse[
            "capo_credentialbroker_control.types.list_credential_provider_pools_response.ListCredentialProviderPoolsResponse"
        ]:
            import capo_credentialbroker_control._operations.aws_tessera_control_plane.list_credential_provider_pools

            (
                output,
                http_response,
            ) = await capo_credentialbroker_control._operations.aws_tessera_control_plane.list_credential_provider_pools.async_list_credential_provider_pools(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListCredentialProviderPools")
        )
        input_: capo_credentialbroker_control.types.list_credential_provider_pools_request.ListCredentialProviderPoolsRequest = {}
        if name_contains is not None:
            input_["name_contains"] = name_contains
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
