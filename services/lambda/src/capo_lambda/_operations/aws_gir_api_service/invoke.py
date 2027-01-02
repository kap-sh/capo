"""Generated from Smithy shape ``com.amazonaws.lambda#Invoke``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_lambda._auth._signers
import capo_lambda._auth._sigv4
import capo_lambda._protocol.eventstream
import capo_lambda.errors.code_artifact_user_deleted_exception
import capo_lambda.errors.code_artifact_user_failed_exception
import capo_lambda.errors.code_artifact_user_pending_exception
import capo_lambda.errors.durable_execution_already_started_exception
import capo_lambda.errors.ec2_access_denied_exception
import capo_lambda.errors.ec2_throttled_exception
import capo_lambda.errors.ec2_unexpected_exception
import capo_lambda.errors.efs_mount_connectivity_exception
import capo_lambda.errors.efs_mount_failure_exception
import capo_lambda.errors.efs_mount_timeout_exception
import capo_lambda.errors.efsio_exception
import capo_lambda.errors.eni_limit_reached_exception
import capo_lambda.errors.eni_not_ready_exception
import capo_lambda.errors.invalid_parameter_value_exception
import capo_lambda.errors.invalid_request_content_exception
import capo_lambda.errors.invalid_runtime_exception
import capo_lambda.errors.invalid_security_group_id_exception
import capo_lambda.errors.invalid_subnet_id_exception
import capo_lambda.errors.invalid_zip_file_exception
import capo_lambda.errors.kms_access_denied_exception
import capo_lambda.errors.kms_disabled_exception
import capo_lambda.errors.kms_invalid_state_exception
import capo_lambda.errors.kms_not_found_exception
import capo_lambda.errors.mode_not_supported_exception
import capo_lambda.errors.no_published_version_exception
import capo_lambda.errors.recursive_invocation_exception
import capo_lambda.errors.request_too_large_exception
import capo_lambda.errors.resource_conflict_exception
import capo_lambda.errors.resource_not_found_exception
import capo_lambda.errors.resource_not_ready_exception
import capo_lambda.errors.runtime_alias_deleted_exception
import capo_lambda.errors.runtime_version_deleted_exception
import capo_lambda.errors.s3_files_mount_connectivity_exception
import capo_lambda.errors.s3_files_mount_failure_exception
import capo_lambda.errors.s3_files_mount_timeout_exception
import capo_lambda.errors.serialized_request_entity_too_large_exception
import capo_lambda.errors.service_exception
import capo_lambda.errors.service_quota_exceeded_exception
import capo_lambda.errors.snap_start_exception
import capo_lambda.errors.snap_start_not_ready_exception
import capo_lambda.errors.snap_start_regeneration_failure_exception
import capo_lambda.errors.snap_start_timeout_exception
import capo_lambda.errors.subnet_ip_address_limit_reached_exception
import capo_lambda.errors.too_many_requests_exception
import capo_lambda.errors.unsupported_media_type_exception
import capo_lambda.types.blob
import capo_lambda.types.invocation_request
import capo_lambda.types.invocation_response
import capo_lambda.types.invocation_type
import capo_lambda.types.log_type
from capo_lambda._protocol.errors import parse_error_metadata_json
from capo_lambda._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_lambda._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_lambda.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "CodeArtifactUserDeletedException":
            raise capo_lambda.errors.code_artifact_user_deleted_exception.CodeArtifactUserDeletedException._from_json(
                data, message, response=response
            )
        case "CodeArtifactUserFailedException":
            raise capo_lambda.errors.code_artifact_user_failed_exception.CodeArtifactUserFailedException._from_json(
                data, message, response=response
            )
        case "CodeArtifactUserPendingException":
            raise capo_lambda.errors.code_artifact_user_pending_exception.CodeArtifactUserPendingException._from_json(
                data, message, response=response
            )
        case "DurableExecutionAlreadyStartedException":
            raise capo_lambda.errors.durable_execution_already_started_exception.DurableExecutionAlreadyStartedException._from_json(
                data, message, response=response
            )
        case "EC2AccessDeniedException":
            raise capo_lambda.errors.ec2_access_denied_exception.EC2AccessDeniedException._from_json(
                data, message, response=response
            )
        case "EC2ThrottledException":
            raise capo_lambda.errors.ec2_throttled_exception.EC2ThrottledException._from_json(
                data, message, response=response
            )
        case "EC2UnexpectedException":
            raise capo_lambda.errors.ec2_unexpected_exception.EC2UnexpectedException._from_json(
                data, message, response=response
            )
        case "EFSIOException":
            raise capo_lambda.errors.efsio_exception.EFSIOException._from_json(
                data, message, response=response
            )
        case "EFSMountConnectivityException":
            raise capo_lambda.errors.efs_mount_connectivity_exception.EFSMountConnectivityException._from_json(
                data, message, response=response
            )
        case "EFSMountFailureException":
            raise capo_lambda.errors.efs_mount_failure_exception.EFSMountFailureException._from_json(
                data, message, response=response
            )
        case "EFSMountTimeoutException":
            raise capo_lambda.errors.efs_mount_timeout_exception.EFSMountTimeoutException._from_json(
                data, message, response=response
            )
        case "ENILimitReachedException":
            raise capo_lambda.errors.eni_limit_reached_exception.ENILimitReachedException._from_json(
                data, message, response=response
            )
        case "ENINotReadyException":
            raise capo_lambda.errors.eni_not_ready_exception.ENINotReadyException._from_json(
                data, message, response=response
            )
        case "InvalidParameterValueException":
            raise capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException._from_json(
                data, message, response=response
            )
        case "InvalidRequestContentException":
            raise capo_lambda.errors.invalid_request_content_exception.InvalidRequestContentException._from_json(
                data, message, response=response
            )
        case "InvalidRuntimeException":
            raise capo_lambda.errors.invalid_runtime_exception.InvalidRuntimeException._from_json(
                data, message, response=response
            )
        case "InvalidSecurityGroupIDException":
            raise capo_lambda.errors.invalid_security_group_id_exception.InvalidSecurityGroupIDException._from_json(
                data, message, response=response
            )
        case "InvalidSubnetIDException":
            raise capo_lambda.errors.invalid_subnet_id_exception.InvalidSubnetIDException._from_json(
                data, message, response=response
            )
        case "InvalidZipFileException":
            raise capo_lambda.errors.invalid_zip_file_exception.InvalidZipFileException._from_json(
                data, message, response=response
            )
        case "KMSAccessDeniedException":
            raise capo_lambda.errors.kms_access_denied_exception.KMSAccessDeniedException._from_json(
                data, message, response=response
            )
        case "KMSDisabledException":
            raise capo_lambda.errors.kms_disabled_exception.KMSDisabledException._from_json(
                data, message, response=response
            )
        case "KMSInvalidStateException":
            raise capo_lambda.errors.kms_invalid_state_exception.KMSInvalidStateException._from_json(
                data, message, response=response
            )
        case "KMSNotFoundException":
            raise capo_lambda.errors.kms_not_found_exception.KMSNotFoundException._from_json(
                data, message, response=response
            )
        case "ModeNotSupportedException":
            raise capo_lambda.errors.mode_not_supported_exception.ModeNotSupportedException._from_json(
                data, message, response=response
            )
        case "NoPublishedVersionException":
            raise capo_lambda.errors.no_published_version_exception.NoPublishedVersionException._from_json(
                data, message, response=response
            )
        case "RecursiveInvocationException":
            raise capo_lambda.errors.recursive_invocation_exception.RecursiveInvocationException._from_json(
                data, message, response=response
            )
        case "RequestTooLargeException":
            raise capo_lambda.errors.request_too_large_exception.RequestTooLargeException._from_json(
                data, message, response=response
            )
        case "ResourceConflictException":
            raise capo_lambda.errors.resource_conflict_exception.ResourceConflictException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_lambda.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ResourceNotReadyException":
            raise capo_lambda.errors.resource_not_ready_exception.ResourceNotReadyException._from_json(
                data, message, response=response
            )
        case "RuntimeAliasDeletedException":
            raise capo_lambda.errors.runtime_alias_deleted_exception.RuntimeAliasDeletedException._from_json(
                data, message, response=response
            )
        case "RuntimeVersionDeletedException":
            raise capo_lambda.errors.runtime_version_deleted_exception.RuntimeVersionDeletedException._from_json(
                data, message, response=response
            )
        case "S3FilesMountConnectivityException":
            raise capo_lambda.errors.s3_files_mount_connectivity_exception.S3FilesMountConnectivityException._from_json(
                data, message, response=response
            )
        case "S3FilesMountFailureException":
            raise capo_lambda.errors.s3_files_mount_failure_exception.S3FilesMountFailureException._from_json(
                data, message, response=response
            )
        case "S3FilesMountTimeoutException":
            raise capo_lambda.errors.s3_files_mount_timeout_exception.S3FilesMountTimeoutException._from_json(
                data, message, response=response
            )
        case "SerializedRequestEntityTooLargeException":
            raise capo_lambda.errors.serialized_request_entity_too_large_exception.SerializedRequestEntityTooLargeException._from_json(
                data, message, response=response
            )
        case "ServiceException":
            raise capo_lambda.errors.service_exception.ServiceException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_lambda.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "SnapStartException":
            raise capo_lambda.errors.snap_start_exception.SnapStartException._from_json(
                data, message, response=response
            )
        case "SnapStartNotReadyException":
            raise capo_lambda.errors.snap_start_not_ready_exception.SnapStartNotReadyException._from_json(
                data, message, response=response
            )
        case "SnapStartRegenerationFailureException":
            raise capo_lambda.errors.snap_start_regeneration_failure_exception.SnapStartRegenerationFailureException._from_json(
                data, message, response=response
            )
        case "SnapStartTimeoutException":
            raise capo_lambda.errors.snap_start_timeout_exception.SnapStartTimeoutException._from_json(
                data, message, response=response
            )
        case "SubnetIPAddressLimitReachedException":
            raise capo_lambda.errors.subnet_ip_address_limit_reached_exception.SubnetIPAddressLimitReachedException._from_json(
                data, message, response=response
            )
        case "TooManyRequestsException":
            raise capo_lambda.errors.too_many_requests_exception.TooManyRequestsException._from_json(
                data, message, response=response
            )
        case "UnsupportedMediaTypeException":
            raise capo_lambda.errors.unsupported_media_type_exception.UnsupportedMediaTypeException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_lambda.types.invocation_response.InvocationResponse:
    payload = b"".join(response.iter_raw())
    out: capo_lambda.types.invocation_response.InvocationResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["payload"] = payload
    if "X-Amz-Function-Error" in response.headers:
        out["function_error"] = response.headers["X-Amz-Function-Error"]
    if "X-Amz-Log-Result" in response.headers:
        out["log_result"] = response.headers["X-Amz-Log-Result"]
    if "X-Amz-Executed-Version" in response.headers:
        out["executed_version"] = response.headers["X-Amz-Executed-Version"]
    if "X-Amz-Durable-Execution-Arn" in response.headers:
        out["durable_execution_arn"] = response.headers["X-Amz-Durable-Execution-Arn"]
    out["status_code"] = response.status
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_lambda.types.invocation_response.InvocationResponse:
    payload = b"".join([chunk async for chunk in response.async_iter_raw()])
    out: capo_lambda.types.invocation_response.InvocationResponse = {}  # type: ignore[typeddict-item]
    if payload:
        out["payload"] = payload
    if "X-Amz-Function-Error" in response.headers:
        out["function_error"] = response.headers["X-Amz-Function-Error"]
    if "X-Amz-Log-Result" in response.headers:
        out["log_result"] = response.headers["X-Amz-Log-Result"]
    if "X-Amz-Executed-Version" in response.headers:
        out["executed_version"] = response.headers["X-Amz-Executed-Version"]
    if "X-Amz-Durable-Execution-Arn" in response.headers:
        out["durable_execution_arn"] = response.headers["X-Amz-Durable-Execution-Arn"]
    out["status_code"] = response.status
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_lambda._auth._signers.Signer | None:
    name_to_schema = {s["name"]: s for s in (auth_schemes or [])}  # noqa: F841
    if (
        options.credentials_provider is not None
        and name_to_schema
        and not name_to_schema.keys() & {"sigv4", "sigv4-s3express"}
    ):
        raise RuntimeError(
            "Endpoint requires an unsupported auth scheme: " + ", ".join(name_to_schema)
        )
    if options.credentials_provider is not None:
        endpoint_scheme = name_to_schema.get("sigv4") or name_to_schema.get(
            "sigv4-s3express"
        )
        if endpoint_scheme is not None or not name_to_schema:
            sigv4_config = capo_lambda._auth._sigv4.build_sigv4_auth_scheme(
                "lambda", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_lambda._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_lambda.types.invocation_request.InvocationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_lambda.types.invocation_type
    import capo_lambda.types.log_type

    url = endpoint.url.rstrip("/") + "/2015-03-31/functions/{FunctionName}/invocations"
    url = url.replace("{FunctionName}", quote(input_["function_name"], safe=""))
    params: list[tuple[str, str]] = []
    if "qualifier" in input_:
        params.append(("Qualifier", input_["qualifier"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "invocation_type" in input_:
        headers["X-Amz-Invocation-Type"] = (
            capo_lambda.types.invocation_type._serialize_json(input_["invocation_type"])
        )
    if "log_type" in input_:
        headers["X-Amz-Log-Type"] = capo_lambda.types.log_type._serialize_json(
            input_["log_type"]
        )
    if "client_context" in input_:
        headers["X-Amz-Client-Context"] = input_["client_context"]
    if "durable_execution_name" in input_:
        headers["X-Amz-Durable-Execution-Name"] = input_["durable_execution_name"]
    if "tenant_id" in input_:
        headers["X-Amz-Tenant-Id"] = input_["tenant_id"]
    if "payload" in input_:
        body: bytes | None = input_["payload"]
        headers["content-type"] = "application/octet-stream"
    else:
        body = b""
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "POST", headers=headers, body=body, context={"signer": signer}
    )


def invoke(
    options: OperationOptions,
    input_: capo_lambda.types.invocation_request.InvocationRequest,
) -> tuple[capo_lambda.types.invocation_response.InvocationResponse, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_invoke(
    options: AsyncOperationOptions,
    input_: capo_lambda.types.invocation_request.InvocationRequest,
) -> tuple[capo_lambda.types.invocation_response.InvocationResponse, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
