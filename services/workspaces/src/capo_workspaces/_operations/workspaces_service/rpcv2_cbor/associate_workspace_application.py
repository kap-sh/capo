"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociateWorkspaceApplication``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_workspaces._auth._signers
import capo_workspaces._auth._sigv4
import capo_workspaces._protocol.eventstream
import capo_workspaces.errors.access_denied_exception
import capo_workspaces.errors.application_not_supported_exception
import capo_workspaces.errors.compute_not_compatible_exception
import capo_workspaces.errors.incompatible_applications_exception
import capo_workspaces.errors.invalid_parameter_values_exception
import capo_workspaces.errors.operating_system_not_compatible_exception
import capo_workspaces.errors.operation_not_supported_exception
import capo_workspaces.errors.resource_already_exists_exception
import capo_workspaces.errors.resource_in_use_exception
import capo_workspaces.errors.resource_not_found_exception
import capo_workspaces.types.associate_workspace_application_request
import capo_workspaces.types.associate_workspace_application_result
import capo_workspaces.types.workspace_resource_association
from capo_workspaces._protocol import cbor
from capo_workspaces._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_workspaces._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_workspaces.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "AccessDeniedException":
            raise capo_workspaces.errors.access_denied_exception.AccessDeniedException._from_cbor(
                data, message, response=response
            )
        case "ApplicationNotSupportedException":
            raise capo_workspaces.errors.application_not_supported_exception.ApplicationNotSupportedException._from_cbor(
                data, message, response=response
            )
        case "ComputeNotCompatibleException":
            raise capo_workspaces.errors.compute_not_compatible_exception.ComputeNotCompatibleException._from_cbor(
                data, message, response=response
            )
        case "IncompatibleApplicationsException":
            raise capo_workspaces.errors.incompatible_applications_exception.IncompatibleApplicationsException._from_cbor(
                data, message, response=response
            )
        case "InvalidParameterValuesException":
            raise capo_workspaces.errors.invalid_parameter_values_exception.InvalidParameterValuesException._from_cbor(
                data, message, response=response
            )
        case "OperatingSystemNotCompatibleException":
            raise capo_workspaces.errors.operating_system_not_compatible_exception.OperatingSystemNotCompatibleException._from_cbor(
                data, message, response=response
            )
        case "OperationNotSupportedException":
            raise capo_workspaces.errors.operation_not_supported_exception.OperationNotSupportedException._from_cbor(
                data, message, response=response
            )
        case "ResourceAlreadyExistsException":
            raise capo_workspaces.errors.resource_already_exists_exception.ResourceAlreadyExistsException._from_cbor(
                data, message, response=response
            )
        case "ResourceInUseException":
            raise capo_workspaces.errors.resource_in_use_exception.ResourceInUseException._from_cbor(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_workspaces.errors.resource_not_found_exception.ResourceNotFoundException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_workspaces.types.associate_workspace_application_result.AssociateWorkspaceApplicationResult:
    out: capo_workspaces.types.associate_workspace_application_result.AssociateWorkspaceApplicationResult = capo_workspaces.types.associate_workspace_application_result._deserialize_cbor(
        cbor.loads(response.read())
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_workspaces.types.associate_workspace_application_result.AssociateWorkspaceApplicationResult:
    out: capo_workspaces.types.associate_workspace_application_result.AssociateWorkspaceApplicationResult = capo_workspaces.types.associate_workspace_application_result._deserialize_cbor(
        cbor.loads(await response.aread())
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_workspaces._auth._signers.Signer | None:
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
            sigv4_config = capo_workspaces._auth._sigv4.build_sigv4_auth_scheme(
                "workspaces", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_workspaces._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_workspaces.types.associate_workspace_application_request.AssociateWorkspaceApplicationRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = (
        endpoint.url.rstrip("/")
        + "/service/WorkspacesService/operation/AssociateWorkspaceApplication"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_workspaces.types.associate_workspace_application_request._serialize_cbor(
            input_
        )
    )
    headers["content-type"] = "application/cbor"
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


def associate_workspace_application(
    options: OperationOptions,
    input_: capo_workspaces.types.associate_workspace_application_request.AssociateWorkspaceApplicationRequest,
) -> tuple[
    capo_workspaces.types.associate_workspace_application_result.AssociateWorkspaceApplicationResult,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_associate_workspace_application(
    options: AsyncOperationOptions,
    input_: capo_workspaces.types.associate_workspace_application_request.AssociateWorkspaceApplicationRequest,
) -> tuple[
    capo_workspaces.types.associate_workspace_application_result.AssociateWorkspaceApplicationResult,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
