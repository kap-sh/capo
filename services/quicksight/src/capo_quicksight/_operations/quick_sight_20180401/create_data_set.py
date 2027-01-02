"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateDataSet``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_quicksight._auth._signers
import capo_quicksight._auth._sigv4
import capo_quicksight._protocol.eventstream
import capo_quicksight.errors.access_denied_exception
import capo_quicksight.errors.conflict_exception
import capo_quicksight.errors.internal_failure_exception
import capo_quicksight.errors.invalid_data_set_parameter_value_exception
import capo_quicksight.errors.invalid_parameter_value_exception
import capo_quicksight.errors.limit_exceeded_exception
import capo_quicksight.errors.resource_exists_exception
import capo_quicksight.errors.resource_not_found_exception
import capo_quicksight.errors.throttling_exception
import capo_quicksight.errors.unsupported_user_edition_exception
import capo_quicksight.types.column_group_list
import capo_quicksight.types.column_level_permission_rule_list
import capo_quicksight.types.create_data_set_request
import capo_quicksight.types.create_data_set_response
import capo_quicksight.types.data_prep_configuration
import capo_quicksight.types.data_set_import_mode
import capo_quicksight.types.data_set_usage_configuration
import capo_quicksight.types.data_set_use_as
import capo_quicksight.types.dataset_parameter_list
import capo_quicksight.types.field_folder_map
import capo_quicksight.types.folder_arn_list
import capo_quicksight.types.logical_table_map
import capo_quicksight.types.performance_configuration
import capo_quicksight.types.physical_table_map
import capo_quicksight.types.resource_permission_list
import capo_quicksight.types.row_level_permission_data_set
import capo_quicksight.types.row_level_permission_tag_configuration
import capo_quicksight.types.semantic_model_configuration
import capo_quicksight.types.tag_list
import capo_quicksight.types.unmaterialized_calculated_column_list
from capo_quicksight._protocol.errors import parse_error_metadata_json
from capo_quicksight._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_quicksight._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_quicksight.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_quicksight.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_quicksight.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalFailureException":
            raise capo_quicksight.errors.internal_failure_exception.InternalFailureException._from_json(
                data, message, response=response
            )
        case "InvalidDataSetParameterValueException":
            raise capo_quicksight.errors.invalid_data_set_parameter_value_exception.InvalidDataSetParameterValueException._from_json(
                data, message, response=response
            )
        case "InvalidParameterValueException":
            raise capo_quicksight.errors.invalid_parameter_value_exception.InvalidParameterValueException._from_json(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_quicksight.errors.limit_exceeded_exception.LimitExceededException._from_json(
                data, message, response=response
            )
        case "ResourceExistsException":
            raise capo_quicksight.errors.resource_exists_exception.ResourceExistsException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_quicksight.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_quicksight.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "UnsupportedUserEditionException":
            raise capo_quicksight.errors.unsupported_user_edition_exception.UnsupportedUserEditionException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_quicksight.types.create_data_set_response.CreateDataSetResponse:
    out: capo_quicksight.types.create_data_set_response.CreateDataSetResponse = (
        capo_quicksight.types.create_data_set_response._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    out["status"] = response.status
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_quicksight.types.create_data_set_response.CreateDataSetResponse:
    out: capo_quicksight.types.create_data_set_response.CreateDataSetResponse = (
        capo_quicksight.types.create_data_set_response._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    out["status"] = response.status
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_quicksight._auth._signers.Signer | None:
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
            sigv4_config = capo_quicksight._auth._sigv4.build_sigv4_auth_scheme(
                "quicksight", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_quicksight._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_quicksight.types.create_data_set_request.CreateDataSetRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/accounts/{AwsAccountId}/data-sets"
    url = url.replace("{AwsAccountId}", quote(input_["aws_account_id"], safe=""))
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_quicksight.types.create_data_set_request._serialize_json(input_),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/json"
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


def create_data_set(
    options: OperationOptions,
    input_: capo_quicksight.types.create_data_set_request.CreateDataSetRequest,
) -> tuple[
    capo_quicksight.types.create_data_set_response.CreateDataSetResponse,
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


async def async_create_data_set(
    options: AsyncOperationOptions,
    input_: capo_quicksight.types.create_data_set_request.CreateDataSetRequest,
) -> tuple[
    capo_quicksight.types.create_data_set_response.CreateDataSetResponse,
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
