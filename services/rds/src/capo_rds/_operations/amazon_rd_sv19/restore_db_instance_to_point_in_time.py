"""Generated from Smithy shape ``com.amazonaws.rds#RestoreDBInstanceToPointInTime``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_rds._auth._signers
import capo_rds._auth._sigv4
import capo_rds._protocol.eventstream
import capo_rds.errors.authorization_not_found_fault
import capo_rds.errors.backup_policy_not_found_fault
import capo_rds.errors.certificate_not_found_fault
import capo_rds.errors.db_capacity_reservation_not_found_fault
import capo_rds.errors.db_instance_already_exists_fault
import capo_rds.errors.db_instance_automated_backup_not_found_fault
import capo_rds.errors.db_instance_not_found_fault
import capo_rds.errors.db_parameter_group_not_found_fault
import capo_rds.errors.db_security_group_not_found_fault
import capo_rds.errors.db_subnet_group_does_not_cover_enough_a_zs
import capo_rds.errors.db_subnet_group_not_found_fault
import capo_rds.errors.domain_not_found_fault
import capo_rds.errors.instance_quota_exceeded_fault
import capo_rds.errors.insufficient_db_instance_capacity_fault
import capo_rds.errors.invalid_db_capacity_reservation_state_fault
import capo_rds.errors.invalid_db_instance_state_fault
import capo_rds.errors.invalid_restore_fault
import capo_rds.errors.invalid_subnet
import capo_rds.errors.invalid_vpc_network_state_fault
import capo_rds.errors.kms_key_not_accessible_fault
import capo_rds.errors.network_type_not_supported
import capo_rds.errors.option_group_not_found_fault
import capo_rds.errors.point_in_time_restore_not_enabled_fault
import capo_rds.errors.provisioned_iops_not_available_in_az_fault
import capo_rds.errors.storage_quota_exceeded_fault
import capo_rds.errors.storage_type_not_supported_fault
import capo_rds.errors.tenant_database_quota_exceeded_fault
import capo_rds.errors.vpc_encryption_control_violation_exception
import capo_rds.types.additional_storage_volumes_list
import capo_rds.types.db_instance
import capo_rds.types.log_type_list
import capo_rds.types.processor_feature_list
import capo_rds.types.restore_db_instance_to_point_in_time_message
import capo_rds.types.restore_db_instance_to_point_in_time_result
import capo_rds.types.string_list
import capo_rds.types.t_stamp
import capo_rds.types.tag_list
import capo_rds.types.tag_specification_list
import capo_rds.types.vpc_security_group_id_list
from capo_rds._protocol.xml import (
    find_error_element,
    fromstring,
    parse_error_metadata,
)
from capo_rds._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_rds._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_rds.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "AuthorizationNotFound":
            raise capo_rds.errors.authorization_not_found_fault.AuthorizationNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "BackupPolicyNotFoundFault":
            raise capo_rds.errors.backup_policy_not_found_fault.BackupPolicyNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "CertificateNotFound":
            raise capo_rds.errors.certificate_not_found_fault.CertificateNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "DBCapacityReservationNotFound":
            raise capo_rds.errors.db_capacity_reservation_not_found_fault.DBCapacityReservationNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "DBInstanceAlreadyExists":
            raise capo_rds.errors.db_instance_already_exists_fault.DBInstanceAlreadyExistsFault._from_query(
                error_el, message, response=response
            )
        case "DBInstanceAutomatedBackupNotFound":
            raise capo_rds.errors.db_instance_automated_backup_not_found_fault.DBInstanceAutomatedBackupNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "DBInstanceNotFound":
            raise capo_rds.errors.db_instance_not_found_fault.DBInstanceNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "DBParameterGroupNotFound":
            raise capo_rds.errors.db_parameter_group_not_found_fault.DBParameterGroupNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "DBSecurityGroupNotFound":
            raise capo_rds.errors.db_security_group_not_found_fault.DBSecurityGroupNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "DBSubnetGroupDoesNotCoverEnoughAZs":
            raise capo_rds.errors.db_subnet_group_does_not_cover_enough_a_zs.DBSubnetGroupDoesNotCoverEnoughAZs._from_query(
                error_el, message, response=response
            )
        case "DBSubnetGroupNotFoundFault":
            raise capo_rds.errors.db_subnet_group_not_found_fault.DBSubnetGroupNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "DomainNotFoundFault":
            raise capo_rds.errors.domain_not_found_fault.DomainNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "InstanceQuotaExceeded":
            raise capo_rds.errors.instance_quota_exceeded_fault.InstanceQuotaExceededFault._from_query(
                error_el, message, response=response
            )
        case "InsufficientDBInstanceCapacity":
            raise capo_rds.errors.insufficient_db_instance_capacity_fault.InsufficientDBInstanceCapacityFault._from_query(
                error_el, message, response=response
            )
        case "InvalidDBCapacityReservationState":
            raise capo_rds.errors.invalid_db_capacity_reservation_state_fault.InvalidDBCapacityReservationStateFault._from_query(
                error_el, message, response=response
            )
        case "InvalidDBInstanceState":
            raise capo_rds.errors.invalid_db_instance_state_fault.InvalidDBInstanceStateFault._from_query(
                error_el, message, response=response
            )
        case "InvalidRestoreFault":
            raise capo_rds.errors.invalid_restore_fault.InvalidRestoreFault._from_query(
                error_el, message, response=response
            )
        case "InvalidSubnet":
            raise capo_rds.errors.invalid_subnet.InvalidSubnet._from_query(
                error_el, message, response=response
            )
        case "InvalidVPCNetworkStateFault":
            raise capo_rds.errors.invalid_vpc_network_state_fault.InvalidVPCNetworkStateFault._from_query(
                error_el, message, response=response
            )
        case "KMSKeyNotAccessibleFault":
            raise capo_rds.errors.kms_key_not_accessible_fault.KMSKeyNotAccessibleFault._from_query(
                error_el, message, response=response
            )
        case "NetworkTypeNotSupported":
            raise capo_rds.errors.network_type_not_supported.NetworkTypeNotSupported._from_query(
                error_el, message, response=response
            )
        case "OptionGroupNotFoundFault":
            raise capo_rds.errors.option_group_not_found_fault.OptionGroupNotFoundFault._from_query(
                error_el, message, response=response
            )
        case "PointInTimeRestoreNotEnabled":
            raise capo_rds.errors.point_in_time_restore_not_enabled_fault.PointInTimeRestoreNotEnabledFault._from_query(
                error_el, message, response=response
            )
        case "ProvisionedIopsNotAvailableInAZFault":
            raise capo_rds.errors.provisioned_iops_not_available_in_az_fault.ProvisionedIopsNotAvailableInAZFault._from_query(
                error_el, message, response=response
            )
        case "StorageQuotaExceeded":
            raise capo_rds.errors.storage_quota_exceeded_fault.StorageQuotaExceededFault._from_query(
                error_el, message, response=response
            )
        case "StorageTypeNotSupported":
            raise capo_rds.errors.storage_type_not_supported_fault.StorageTypeNotSupportedFault._from_query(
                error_el, message, response=response
            )
        case "TenantDatabaseQuotaExceeded":
            raise capo_rds.errors.tenant_database_quota_exceeded_fault.TenantDatabaseQuotaExceededFault._from_query(
                error_el, message, response=response
            )
        case "VpcEncryptionControlViolationException":
            raise capo_rds.errors.vpc_encryption_control_violation_exception.VpcEncryptionControlViolationException._from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_rds.types.restore_db_instance_to_point_in_time_result.RestoreDBInstanceToPointInTimeResult:
    root = fromstring(response.read())
    result = root.find("RestoreDBInstanceToPointInTimeResult")
    out: capo_rds.types.restore_db_instance_to_point_in_time_result.RestoreDBInstanceToPointInTimeResult = capo_rds.types.restore_db_instance_to_point_in_time_result._deserialize_query(
        result if result is not None else root
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_rds.types.restore_db_instance_to_point_in_time_result.RestoreDBInstanceToPointInTimeResult:
    root = fromstring(await response.aread())
    result = root.find("RestoreDBInstanceToPointInTimeResult")
    out: capo_rds.types.restore_db_instance_to_point_in_time_result.RestoreDBInstanceToPointInTimeResult = capo_rds.types.restore_db_instance_to_point_in_time_result._deserialize_query(
        result if result is not None else root
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_rds._auth._signers.Signer | None:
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
            sigv4_config = capo_rds._auth._sigv4.build_sigv4_auth_scheme(
                "rds", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_rds._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_rds.types.restore_db_instance_to_point_in_time_message.RestoreDBInstanceToPointInTimeMessage,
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
    pairs.append(("Action", "RestoreDBInstanceToPointInTime"))
    pairs.append(("Version", "2014-10-31"))
    capo_rds.types.restore_db_instance_to_point_in_time_message._serialize_query(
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


def restore_db_instance_to_point_in_time(
    options: OperationOptions,
    input_: capo_rds.types.restore_db_instance_to_point_in_time_message.RestoreDBInstanceToPointInTimeMessage,
) -> tuple[
    capo_rds.types.restore_db_instance_to_point_in_time_result.RestoreDBInstanceToPointInTimeResult,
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


async def async_restore_db_instance_to_point_in_time(
    options: AsyncOperationOptions,
    input_: capo_rds.types.restore_db_instance_to_point_in_time_message.RestoreDBInstanceToPointInTimeMessage,
) -> tuple[
    capo_rds.types.restore_db_instance_to_point_in_time_result.RestoreDBInstanceToPointInTimeResult,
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
