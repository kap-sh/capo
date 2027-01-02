"""Generated from Smithy shape ``com.amazonaws.codedeploy#RegisterOnPremisesInstance``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_codedeploy._auth._signers
import capo_codedeploy._auth._sigv4
import capo_codedeploy._protocol.eventstream
import capo_codedeploy.errors.iam_arn_required_exception
import capo_codedeploy.errors.iam_session_arn_already_registered_exception
import capo_codedeploy.errors.iam_user_arn_already_registered_exception
import capo_codedeploy.errors.iam_user_arn_required_exception
import capo_codedeploy.errors.instance_name_already_registered_exception
import capo_codedeploy.errors.instance_name_required_exception
import capo_codedeploy.errors.invalid_iam_session_arn_exception
import capo_codedeploy.errors.invalid_iam_user_arn_exception
import capo_codedeploy.errors.invalid_instance_name_exception
import capo_codedeploy.errors.multiple_iam_arns_provided_exception
import capo_codedeploy.types.register_on_premises_instance_input
from capo_codedeploy._protocol import cbor
from capo_codedeploy._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_codedeploy._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_codedeploy.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "IamArnRequiredException":
            raise capo_codedeploy.errors.iam_arn_required_exception.IamArnRequiredException._from_cbor(
                data, message, response=response
            )
        case "IamSessionArnAlreadyRegisteredException":
            raise capo_codedeploy.errors.iam_session_arn_already_registered_exception.IamSessionArnAlreadyRegisteredException._from_cbor(
                data, message, response=response
            )
        case "IamUserArnAlreadyRegisteredException":
            raise capo_codedeploy.errors.iam_user_arn_already_registered_exception.IamUserArnAlreadyRegisteredException._from_cbor(
                data, message, response=response
            )
        case "IamUserArnRequiredException":
            raise capo_codedeploy.errors.iam_user_arn_required_exception.IamUserArnRequiredException._from_cbor(
                data, message, response=response
            )
        case "InstanceNameAlreadyRegisteredException":
            raise capo_codedeploy.errors.instance_name_already_registered_exception.InstanceNameAlreadyRegisteredException._from_cbor(
                data, message, response=response
            )
        case "InstanceNameRequiredException":
            raise capo_codedeploy.errors.instance_name_required_exception.InstanceNameRequiredException._from_cbor(
                data, message, response=response
            )
        case "InvalidIamSessionArnException":
            raise capo_codedeploy.errors.invalid_iam_session_arn_exception.InvalidIamSessionArnException._from_cbor(
                data, message, response=response
            )
        case "InvalidIamUserArnException":
            raise capo_codedeploy.errors.invalid_iam_user_arn_exception.InvalidIamUserArnException._from_cbor(
                data, message, response=response
            )
        case "InvalidInstanceNameException":
            raise capo_codedeploy.errors.invalid_instance_name_exception.InvalidInstanceNameException._from_cbor(
                data, message, response=response
            )
        case "MultipleIamArnsProvidedException":
            raise capo_codedeploy.errors.multiple_iam_arns_provided_exception.MultipleIamArnsProvidedException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_codedeploy._auth._signers.Signer | None:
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
            sigv4_config = capo_codedeploy._auth._sigv4.build_sigv4_auth_scheme(
                "codedeploy", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_codedeploy._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_codedeploy.types.register_on_premises_instance_input.RegisterOnPremisesInstanceInput,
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
        + "/service/CodeDeploy_20141006/operation/RegisterOnPremisesInstance"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_codedeploy.types.register_on_premises_instance_input._serialize_cbor(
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


def register_on_premises_instance(
    options: OperationOptions,
    input_: capo_codedeploy.types.register_on_premises_instance_input.RegisterOnPremisesInstanceInput,
) -> tuple[None, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            response.read()
            raise_error(response, handle_error)
        return None, response
    except BaseException:
        response.close()
        raise


async def async_register_on_premises_instance(
    options: AsyncOperationOptions,
    input_: capo_codedeploy.types.register_on_premises_instance_input.RegisterOnPremisesInstanceInput,
) -> tuple[None, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            await response.aread()
            raise_error(response, handle_error)
        return None, response
    except BaseException:
        await response.aclose()
        raise
