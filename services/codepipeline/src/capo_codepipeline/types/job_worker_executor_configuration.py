"""Generated from Smithy shape ``com.amazonaws.codepipeline#JobWorkerExecutorConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.polling_account_list
    import capo_codepipeline.types.polling_service_principal_list


class JobWorkerExecutorConfiguration(TypedDict, closed=True):
    polling_accounts: NotRequired[
        "capo_codepipeline.types.polling_account_list.PollingAccountList"
    ]
    """<p>The accounts in which the job worker is configured and might poll for jobs as part of the action execution.</p>"""
    polling_service_principals: NotRequired[
        "capo_codepipeline.types.polling_service_principal_list.PollingServicePrincipalList"
    ]
    """<p>The service Principals in which the job worker is configured and might poll for jobs as part of the action execution.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: JobWorkerExecutorConfiguration) -> dict:
    out: dict = {}
    if "polling_accounts" in value:
        import capo_codepipeline.types.polling_account_list

        out["pollingAccounts"] = (
            capo_codepipeline.types.polling_account_list._serialize_aws_json_1_1(
                value["polling_accounts"]
            )
        )
    if "polling_service_principals" in value:
        import capo_codepipeline.types.polling_service_principal_list

        out["pollingServicePrincipals"] = (
            capo_codepipeline.types.polling_service_principal_list._serialize_aws_json_1_1(
                value["polling_service_principals"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> JobWorkerExecutorConfiguration:
    out: JobWorkerExecutorConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("pollingAccounts") is not None:
        import capo_codepipeline.types.polling_account_list

        out["polling_accounts"] = (
            capo_codepipeline.types.polling_account_list._deserialize_aws_json_1_1(
                data["pollingAccounts"]
            )
        )
    if data.get("pollingServicePrincipals") is not None:
        import capo_codepipeline.types.polling_service_principal_list

        out["polling_service_principals"] = (
            capo_codepipeline.types.polling_service_principal_list._deserialize_aws_json_1_1(
                data["pollingServicePrincipals"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: JobWorkerExecutorConfiguration) -> dict:
    out: dict = {}
    if "polling_accounts" in value:
        import capo_codepipeline.types.polling_account_list

        out["pollingAccounts"] = (
            capo_codepipeline.types.polling_account_list._serialize_cbor(
                value["polling_accounts"]
            )
        )
    if "polling_service_principals" in value:
        import capo_codepipeline.types.polling_service_principal_list

        out["pollingServicePrincipals"] = (
            capo_codepipeline.types.polling_service_principal_list._serialize_cbor(
                value["polling_service_principals"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> JobWorkerExecutorConfiguration:
    out: JobWorkerExecutorConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("pollingAccounts") is not None:
        import capo_codepipeline.types.polling_account_list

        out["polling_accounts"] = (
            capo_codepipeline.types.polling_account_list._deserialize_cbor(
                data["pollingAccounts"]
            )
        )
    if data.get("pollingServicePrincipals") is not None:
        import capo_codepipeline.types.polling_service_principal_list

        out["polling_service_principals"] = (
            capo_codepipeline.types.polling_service_principal_list._deserialize_cbor(
                data["pollingServicePrincipals"]
            )
        )
    return out
