"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#CreateRule``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_elastic_load_balancing_v2._auth._signers
import capo_elastic_load_balancing_v2._auth._sigv4
import capo_elastic_load_balancing_v2._protocol.eventstream
import capo_elastic_load_balancing_v2.errors.incompatible_protocols_exception
import capo_elastic_load_balancing_v2.errors.invalid_configuration_request_exception
import capo_elastic_load_balancing_v2.errors.invalid_load_balancer_action_exception
import capo_elastic_load_balancing_v2.errors.listener_not_found_exception
import capo_elastic_load_balancing_v2.errors.priority_in_use_exception
import capo_elastic_load_balancing_v2.errors.target_group_association_limit_exception
import capo_elastic_load_balancing_v2.errors.target_group_not_found_exception
import capo_elastic_load_balancing_v2.errors.too_many_actions_exception
import capo_elastic_load_balancing_v2.errors.too_many_registrations_for_target_id_exception
import capo_elastic_load_balancing_v2.errors.too_many_rules_exception
import capo_elastic_load_balancing_v2.errors.too_many_tags_exception
import capo_elastic_load_balancing_v2.errors.too_many_target_groups_exception
import capo_elastic_load_balancing_v2.errors.too_many_targets_exception
import capo_elastic_load_balancing_v2.errors.too_many_unique_target_groups_per_load_balancer_exception
import capo_elastic_load_balancing_v2.errors.unsupported_protocol_exception
import capo_elastic_load_balancing_v2.types.actions
import capo_elastic_load_balancing_v2.types.create_rule_input
import capo_elastic_load_balancing_v2.types.create_rule_output
import capo_elastic_load_balancing_v2.types.rule_condition_list
import capo_elastic_load_balancing_v2.types.rule_transform_list
import capo_elastic_load_balancing_v2.types.rules
import capo_elastic_load_balancing_v2.types.tag_list
from capo_elastic_load_balancing_v2._protocol.errors import (
    find_error_element,
    parse_error_metadata,
)
from capo_elastic_load_balancing_v2._protocol.xml import (
    fromstring,
)
from capo_elastic_load_balancing_v2._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_elastic_load_balancing_v2._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_elastic_load_balancing_v2.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "IncompatibleProtocols":
            raise capo_elastic_load_balancing_v2.errors.incompatible_protocols_exception.IncompatibleProtocolsException.from_query(
                error_el, message, response=response
            )
        case "InvalidConfigurationRequest":
            raise capo_elastic_load_balancing_v2.errors.invalid_configuration_request_exception.InvalidConfigurationRequestException.from_query(
                error_el, message, response=response
            )
        case "InvalidLoadBalancerAction":
            raise capo_elastic_load_balancing_v2.errors.invalid_load_balancer_action_exception.InvalidLoadBalancerActionException.from_query(
                error_el, message, response=response
            )
        case "ListenerNotFound":
            raise capo_elastic_load_balancing_v2.errors.listener_not_found_exception.ListenerNotFoundException.from_query(
                error_el, message, response=response
            )
        case "PriorityInUse":
            raise capo_elastic_load_balancing_v2.errors.priority_in_use_exception.PriorityInUseException.from_query(
                error_el, message, response=response
            )
        case "TargetGroupAssociationLimit":
            raise capo_elastic_load_balancing_v2.errors.target_group_association_limit_exception.TargetGroupAssociationLimitException.from_query(
                error_el, message, response=response
            )
        case "TargetGroupNotFound":
            raise capo_elastic_load_balancing_v2.errors.target_group_not_found_exception.TargetGroupNotFoundException.from_query(
                error_el, message, response=response
            )
        case "TooManyActions":
            raise capo_elastic_load_balancing_v2.errors.too_many_actions_exception.TooManyActionsException.from_query(
                error_el, message, response=response
            )
        case "TooManyRegistrationsForTargetId":
            raise capo_elastic_load_balancing_v2.errors.too_many_registrations_for_target_id_exception.TooManyRegistrationsForTargetIdException.from_query(
                error_el, message, response=response
            )
        case "TooManyRules":
            raise capo_elastic_load_balancing_v2.errors.too_many_rules_exception.TooManyRulesException.from_query(
                error_el, message, response=response
            )
        case "TooManyTags":
            raise capo_elastic_load_balancing_v2.errors.too_many_tags_exception.TooManyTagsException.from_query(
                error_el, message, response=response
            )
        case "TooManyTargetGroups":
            raise capo_elastic_load_balancing_v2.errors.too_many_target_groups_exception.TooManyTargetGroupsException.from_query(
                error_el, message, response=response
            )
        case "TooManyTargets":
            raise capo_elastic_load_balancing_v2.errors.too_many_targets_exception.TooManyTargetsException.from_query(
                error_el, message, response=response
            )
        case "TooManyUniqueTargetGroupsPerLoadBalancer":
            raise capo_elastic_load_balancing_v2.errors.too_many_unique_target_groups_per_load_balancer_exception.TooManyUniqueTargetGroupsPerLoadBalancerException.from_query(
                error_el, message, response=response
            )
        case "UnsupportedProtocol":
            raise capo_elastic_load_balancing_v2.errors.unsupported_protocol_exception.UnsupportedProtocolException.from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_elastic_load_balancing_v2.types.create_rule_output.CreateRuleOutput:
    root = fromstring(response.read())
    result = root.find("CreateRuleResult")
    out: capo_elastic_load_balancing_v2.types.create_rule_output.CreateRuleOutput = (
        capo_elastic_load_balancing_v2.types.create_rule_output.deserialize_query(
            result if result is not None else root
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_elastic_load_balancing_v2.types.create_rule_output.CreateRuleOutput:
    root = fromstring(await response.aread())
    result = root.find("CreateRuleResult")
    out: capo_elastic_load_balancing_v2.types.create_rule_output.CreateRuleOutput = (
        capo_elastic_load_balancing_v2.types.create_rule_output.deserialize_query(
            result if result is not None else root
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_elastic_load_balancing_v2._auth._signers.Signer | None:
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
                capo_elastic_load_balancing_v2._auth._sigv4.build_sigv4_auth_scheme(
                    "elasticloadbalancing", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_elastic_load_balancing_v2._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_elastic_load_balancing_v2.types.create_rule_input.CreateRuleInput,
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
    pairs: list[tuple[str, str]] = []
    pairs.append(("Action", "CreateRule"))
    pairs.append(("Version", "2015-12-01"))
    capo_elastic_load_balancing_v2.types.create_rule_input.serialize_query(
        input_, pairs, ""
    )
    body: bytes | None = urlencode(pairs).encode()
    headers["content-type"] = "application/x-www-form-urlencoded"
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


def create_rule(
    options: OperationOptions,
    input_: capo_elastic_load_balancing_v2.types.create_rule_input.CreateRuleInput,
) -> tuple[
    capo_elastic_load_balancing_v2.types.create_rule_output.CreateRuleOutput,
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


async def async_create_rule(
    options: AsyncOperationOptions,
    input_: capo_elastic_load_balancing_v2.types.create_rule_input.CreateRuleInput,
) -> tuple[
    capo_elastic_load_balancing_v2.types.create_rule_output.CreateRuleOutput,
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
