"""Generated from Smithy shape ``com.amazonaws.applicationsignals#ListServiceLevelObjectives``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_application_signals._auth._signers
import capo_application_signals._auth._sigv4
import capo_application_signals._protocol.eventstream
import capo_application_signals.errors.throttling_exception
import capo_application_signals.errors.validation_exception
import capo_application_signals.types.attributes
import capo_application_signals.types.dependency_config
import capo_application_signals.types.list_service_level_objectives_input
import capo_application_signals.types.list_service_level_objectives_output
import capo_application_signals.types.metric_source
import capo_application_signals.types.metric_source_types
import capo_application_signals.types.service_level_objective_summaries
from capo_application_signals._protocol.errors import parse_error_metadata_json
from capo_application_signals._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_application_signals._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_application_signals.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ThrottlingException":
            raise capo_application_signals.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_application_signals.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_application_signals.types.list_service_level_objectives_output.ListServiceLevelObjectivesOutput:
    out: capo_application_signals.types.list_service_level_objectives_output.ListServiceLevelObjectivesOutput = capo_application_signals.types.list_service_level_objectives_output._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_application_signals.types.list_service_level_objectives_output.ListServiceLevelObjectivesOutput:
    out: capo_application_signals.types.list_service_level_objectives_output.ListServiceLevelObjectivesOutput = capo_application_signals.types.list_service_level_objectives_output._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_application_signals._auth._signers.Signer | None:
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
            sigv4_config = (
                capo_application_signals._auth._sigv4.build_sigv4_auth_scheme(
                    "application-signals", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_application_signals._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_application_signals.types.list_service_level_objectives_input.ListServiceLevelObjectivesInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/slos"
    params: list[tuple[str, str]] = []
    if "operation_name" in input_:
        params.append(("OperationName", input_["operation_name"]))
    if "max_results" in input_:
        params.append(("MaxResults", str(input_["max_results"])))
    if "next_token" in input_:
        params.append(("NextToken", input_["next_token"]))
    if "include_linked_accounts" in input_:
        params.append(
            (
                "IncludeLinkedAccounts",
                "true" if input_["include_linked_accounts"] else "false",
            )
        )
    if "slo_owner_aws_account_id" in input_:
        params.append(("SloOwnerAwsAccountId", input_["slo_owner_aws_account_id"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_application_signals.types.list_service_level_objectives_input._serialize_json(
            input_
        ),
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


def list_service_level_objectives(
    options: OperationOptions,
    input_: capo_application_signals.types.list_service_level_objectives_input.ListServiceLevelObjectivesInput,
) -> tuple[
    capo_application_signals.types.list_service_level_objectives_output.ListServiceLevelObjectivesOutput,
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


async def async_list_service_level_objectives(
    options: AsyncOperationOptions,
    input_: capo_application_signals.types.list_service_level_objectives_input.ListServiceLevelObjectivesInput,
) -> tuple[
    capo_application_signals.types.list_service_level_objectives_output.ListServiceLevelObjectivesOutput,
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
