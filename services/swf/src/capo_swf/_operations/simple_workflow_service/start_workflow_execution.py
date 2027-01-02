"""Generated from Smithy shape ``com.amazonaws.swf#StartWorkflowExecution``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_swf._auth._signers
import capo_swf._auth._sigv4
import capo_swf._protocol.eventstream
import capo_swf.errors.default_undefined_fault
import capo_swf.errors.limit_exceeded_fault
import capo_swf.errors.operation_not_permitted_fault
import capo_swf.errors.type_deprecated_fault
import capo_swf.errors.unknown_resource_fault
import capo_swf.errors.workflow_execution_already_started_fault
import capo_swf.types.child_policy
import capo_swf.types.run
import capo_swf.types.start_workflow_execution_input
import capo_swf.types.tag_list
import capo_swf.types.task_list
import capo_swf.types.workflow_type
from capo_swf._protocol.errors import parse_error_metadata_json
from capo_swf._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_swf._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_swf.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "DefaultUndefinedFault":
            raise capo_swf.errors.default_undefined_fault.DefaultUndefinedFault._from_aws_json_1_0(
                data, message, response=response
            )
        case "LimitExceededFault":
            raise capo_swf.errors.limit_exceeded_fault.LimitExceededFault._from_aws_json_1_0(
                data, message, response=response
            )
        case "OperationNotPermittedFault":
            raise capo_swf.errors.operation_not_permitted_fault.OperationNotPermittedFault._from_aws_json_1_0(
                data, message, response=response
            )
        case "TypeDeprecatedFault":
            raise capo_swf.errors.type_deprecated_fault.TypeDeprecatedFault._from_aws_json_1_0(
                data, message, response=response
            )
        case "UnknownResourceFault":
            raise capo_swf.errors.unknown_resource_fault.UnknownResourceFault._from_aws_json_1_0(
                data, message, response=response
            )
        case "WorkflowExecutionAlreadyStartedFault":
            raise capo_swf.errors.workflow_execution_already_started_fault.WorkflowExecutionAlreadyStartedFault._from_aws_json_1_0(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(response: zapros.Response) -> capo_swf.types.run.Run:
    out: capo_swf.types.run.Run = capo_swf.types.run._deserialize_aws_json_1_0(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(response: zapros.Response) -> capo_swf.types.run.Run:
    out: capo_swf.types.run.Run = capo_swf.types.run._deserialize_aws_json_1_0(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_swf._auth._signers.Signer | None:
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
            sigv4_config = capo_swf._auth._sigv4.build_sigv4_auth_scheme(
                "swf", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_swf._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_swf.types.start_workflow_execution_input.StartWorkflowExecutionInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "SimpleWorkflowService.StartWorkflowExecution"
    body: bytes | None = json.dumps(
        capo_swf.types.start_workflow_execution_input._serialize_aws_json_1_0(input_),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.0"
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


def start_workflow_execution(
    options: OperationOptions,
    input_: capo_swf.types.start_workflow_execution_input.StartWorkflowExecutionInput,
) -> tuple[capo_swf.types.run.Run, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_start_workflow_execution(
    options: AsyncOperationOptions,
    input_: capo_swf.types.start_workflow_execution_input.StartWorkflowExecutionInput,
) -> tuple[capo_swf.types.run.Run, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
