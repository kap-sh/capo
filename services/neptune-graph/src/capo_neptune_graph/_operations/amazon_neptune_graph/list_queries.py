"""Generated from Smithy shape ``com.amazonaws.neptunegraph#ListQueries``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_neptune_graph._auth._signers
import capo_neptune_graph._auth._sigv4
import capo_neptune_graph._protocol.eventstream
import capo_neptune_graph.errors.access_denied_exception
import capo_neptune_graph.errors.internal_server_exception
import capo_neptune_graph.errors.throttling_exception
import capo_neptune_graph.errors.validation_exception
import capo_neptune_graph.types.list_queries_input
import capo_neptune_graph.types.list_queries_output
import capo_neptune_graph.types.query_state_input
import capo_neptune_graph.types.query_summary_list
from capo_neptune_graph._protocol.errors import parse_error_metadata_json
from capo_neptune_graph._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_neptune_graph._rule_engine._endpoint_runtime import add_host_prefix
from capo_neptune_graph._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_neptune_graph.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_neptune_graph.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_neptune_graph.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_neptune_graph.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_neptune_graph.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_neptune_graph.types.list_queries_output.ListQueriesOutput:
    out: capo_neptune_graph.types.list_queries_output.ListQueriesOutput = (
        capo_neptune_graph.types.list_queries_output._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_neptune_graph.types.list_queries_output.ListQueriesOutput:
    out: capo_neptune_graph.types.list_queries_output.ListQueriesOutput = (
        capo_neptune_graph.types.list_queries_output._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_neptune_graph._auth._signers.Signer | None:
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
            sigv4_config = capo_neptune_graph._auth._sigv4.build_sigv4_auth_scheme(
                "neptune-graph", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_neptune_graph._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_neptune_graph.types.list_queries_input.ListQueriesInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseFIPS=options.use_fips,
            UseDualStack=options.use_dual_stack,
            Endpoint=options.endpoint,
            ApiType="DataPlane",
        )
    )  # noqa: F841
    import capo_neptune_graph.types.query_state_input

    url = add_host_prefix(
        endpoint.url,
        "{graphIdentifier}.",
        {"graphIdentifier": input_.get("graph_identifier")},
    )
    url = url.rstrip("/") + "/queries"
    params: list[tuple[str, str]] = []
    if "max_results" in input_:
        params.append(("maxResults", str(input_["max_results"])))
    if "state" in input_:
        params.append(
            (
                "state",
                capo_neptune_graph.types.query_state_input._serialize_json(
                    input_["state"]
                ),
            )
        )
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "graph_identifier" in input_:
        headers["graphIdentifier"] = input_["graph_identifier"]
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


def list_queries(
    options: OperationOptions,
    input_: capo_neptune_graph.types.list_queries_input.ListQueriesInput,
) -> tuple[
    capo_neptune_graph.types.list_queries_output.ListQueriesOutput, zapros.Response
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


async def async_list_queries(
    options: AsyncOperationOptions,
    input_: capo_neptune_graph.types.list_queries_input.ListQueriesInput,
) -> tuple[
    capo_neptune_graph.types.list_queries_output.ListQueriesOutput, zapros.Response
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
