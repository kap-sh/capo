"""Generated from Smithy shape ``com.amazonaws.ssm#CreateAssociationBatch``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_ssm._auth._signers
import capo_ssm._auth._sigv4
import capo_ssm._protocol.eventstream
import capo_ssm.errors.association_limit_exceeded
import capo_ssm.errors.duplicate_instance_id
import capo_ssm.errors.internal_server_error
import capo_ssm.errors.invalid_document
import capo_ssm.errors.invalid_document_version
import capo_ssm.errors.invalid_instance_id
import capo_ssm.errors.invalid_output_location
import capo_ssm.errors.invalid_parameters
import capo_ssm.errors.invalid_schedule
import capo_ssm.errors.invalid_target
import capo_ssm.errors.invalid_target_maps
import capo_ssm.errors.unsupported_platform_type
import capo_ssm.types.association_description_list
import capo_ssm.types.create_association_batch_request
import capo_ssm.types.create_association_batch_request_entries
import capo_ssm.types.create_association_batch_result
import capo_ssm.types.failed_create_association_list
from capo_ssm._protocol.errors import parse_error_metadata_json
from capo_ssm._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_ssm._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_ssm.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AssociationLimitExceeded":
            raise capo_ssm.errors.association_limit_exceeded.AssociationLimitExceeded._from_aws_json_1_1(
                data, message, response=response
            )
        case "DuplicateInstanceId":
            raise capo_ssm.errors.duplicate_instance_id.DuplicateInstanceId._from_aws_json_1_1(
                data, message, response=response
            )
        case "InternalServerError":
            raise capo_ssm.errors.internal_server_error.InternalServerError._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidDocument":
            raise capo_ssm.errors.invalid_document.InvalidDocument._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidDocumentVersion":
            raise capo_ssm.errors.invalid_document_version.InvalidDocumentVersion._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidInstanceId":
            raise capo_ssm.errors.invalid_instance_id.InvalidInstanceId._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidOutputLocation":
            raise capo_ssm.errors.invalid_output_location.InvalidOutputLocation._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameters":
            raise capo_ssm.errors.invalid_parameters.InvalidParameters._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidSchedule":
            raise capo_ssm.errors.invalid_schedule.InvalidSchedule._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidTarget":
            raise capo_ssm.errors.invalid_target.InvalidTarget._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidTargetMaps":
            raise capo_ssm.errors.invalid_target_maps.InvalidTargetMaps._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedPlatformType":
            raise capo_ssm.errors.unsupported_platform_type.UnsupportedPlatformType._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_ssm.types.create_association_batch_result.CreateAssociationBatchResult:
    out: capo_ssm.types.create_association_batch_result.CreateAssociationBatchResult = (
        capo_ssm.types.create_association_batch_result._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_ssm.types.create_association_batch_result.CreateAssociationBatchResult:
    out: capo_ssm.types.create_association_batch_result.CreateAssociationBatchResult = (
        capo_ssm.types.create_association_batch_result._deserialize_aws_json_1_1(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_ssm._auth._signers.Signer | None:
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
            sigv4_config = capo_ssm._auth._sigv4.build_sigv4_auth_scheme(
                "ssm", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_ssm._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_ssm.types.create_association_batch_request.CreateAssociationBatchRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "AmazonSSM.CreateAssociationBatch"
    body: bytes | None = json.dumps(
        capo_ssm.types.create_association_batch_request._serialize_aws_json_1_1(input_),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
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


def create_association_batch(
    options: OperationOptions,
    input_: capo_ssm.types.create_association_batch_request.CreateAssociationBatchRequest,
) -> tuple[
    capo_ssm.types.create_association_batch_result.CreateAssociationBatchResult,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_create_association_batch(
    options: AsyncOperationOptions,
    input_: capo_ssm.types.create_association_batch_request.CreateAssociationBatchRequest,
) -> tuple[
    capo_ssm.types.create_association_batch_result.CreateAssociationBatchResult,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
