"""Generated from Smithy shape ``com.amazonaws.sagemakerfeaturestoreruntime#GetRecord``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_sagemaker_featurestore_runtime._auth._signers
import capo_sagemaker_featurestore_runtime._auth._sigv4
import capo_sagemaker_featurestore_runtime._protocol.eventstream
import capo_sagemaker_featurestore_runtime.errors.access_forbidden
import capo_sagemaker_featurestore_runtime.errors.internal_failure
import capo_sagemaker_featurestore_runtime.errors.resource_not_found
import capo_sagemaker_featurestore_runtime.errors.service_unavailable
import capo_sagemaker_featurestore_runtime.errors.validation_error
import capo_sagemaker_featurestore_runtime.types.expiration_time_response
import capo_sagemaker_featurestore_runtime.types.feature_names
import capo_sagemaker_featurestore_runtime.types.get_record_request
import capo_sagemaker_featurestore_runtime.types.get_record_response
import capo_sagemaker_featurestore_runtime.types.record
from capo_sagemaker_featurestore_runtime._protocol.errors import (
    parse_error_metadata_json,
)
from capo_sagemaker_featurestore_runtime._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_sagemaker_featurestore_runtime._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sagemaker_featurestore_runtime.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessForbidden":
            raise capo_sagemaker_featurestore_runtime.errors.access_forbidden.AccessForbidden._from_json(
                data, message, response=response
            )
        case "InternalFailure":
            raise capo_sagemaker_featurestore_runtime.errors.internal_failure.InternalFailure._from_json(
                data, message, response=response
            )
        case "ResourceNotFound":
            raise capo_sagemaker_featurestore_runtime.errors.resource_not_found.ResourceNotFound._from_json(
                data, message, response=response
            )
        case "ServiceUnavailable":
            raise capo_sagemaker_featurestore_runtime.errors.service_unavailable.ServiceUnavailable._from_json(
                data, message, response=response
            )
        case "ValidationError":
            raise capo_sagemaker_featurestore_runtime.errors.validation_error.ValidationError._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sagemaker_featurestore_runtime.types.get_record_response.GetRecordResponse:
    out: capo_sagemaker_featurestore_runtime.types.get_record_response.GetRecordResponse = capo_sagemaker_featurestore_runtime.types.get_record_response._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sagemaker_featurestore_runtime.types.get_record_response.GetRecordResponse:
    out: capo_sagemaker_featurestore_runtime.types.get_record_response.GetRecordResponse = capo_sagemaker_featurestore_runtime.types.get_record_response._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_sagemaker_featurestore_runtime._auth._signers.Signer | None:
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
            sigv4_config = capo_sagemaker_featurestore_runtime._auth._sigv4.build_sigv4_auth_scheme(
                "sagemaker", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_sagemaker_featurestore_runtime._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sagemaker_featurestore_runtime.types.get_record_request.GetRecordRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_sagemaker_featurestore_runtime.types.expiration_time_response

    url = endpoint.url.rstrip("/") + "/FeatureGroup/{FeatureGroupName}"
    url = url.replace(
        "{FeatureGroupName}", quote(input_["feature_group_name"], safe="")
    )
    params: list[tuple[str, str]] = []
    if "record_identifier_value_as_string" in input_:
        params.append(
            (
                "RecordIdentifierValueAsString",
                input_["record_identifier_value_as_string"],
            )
        )
    if "feature_names" in input_:
        for item in input_["feature_names"]:
            params.append(("FeatureName", item))
    if "expiration_time_response" in input_:
        params.append(
            (
                "ExpirationTimeResponse",
                capo_sagemaker_featurestore_runtime.types.expiration_time_response._serialize_json(
                    input_["expiration_time_response"]
                ),
            )
        )
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = None
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "GET", headers=headers, body=body, context={"signer": signer}
    )


def get_record(
    options: OperationOptions,
    input_: capo_sagemaker_featurestore_runtime.types.get_record_request.GetRecordRequest,
) -> tuple[
    capo_sagemaker_featurestore_runtime.types.get_record_response.GetRecordResponse,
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


async def async_get_record(
    options: AsyncOperationOptions,
    input_: capo_sagemaker_featurestore_runtime.types.get_record_request.GetRecordRequest,
) -> tuple[
    capo_sagemaker_featurestore_runtime.types.get_record_response.GetRecordResponse,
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
