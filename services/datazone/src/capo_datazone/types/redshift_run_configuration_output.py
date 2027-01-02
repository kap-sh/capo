"""Generated from Smithy shape ``com.amazonaws.datazone#RedshiftRunConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.redshift_credential_configuration
    import capo_datazone.types.redshift_storage
    import capo_datazone.types.relational_filter_configurations


class RedshiftRunConfigurationOutput(TypedDict, closed=True):
    account_id: NotRequired["str"]
    """<p>The ID of the Amazon Web Services account included in the configuration details of the Amazon Redshift data source.</p>"""
    region: NotRequired["str"]
    """<p>The Amazon Web Services region included in the configuration details of the Amazon Redshift data source.</p>"""
    data_access_role: NotRequired["str"]
    """<p>The data access role included in the configuration details of the Amazon Redshift data source.</p>"""
    relational_filter_configurations: "capo_datazone.types.relational_filter_configurations.RelationalFilterConfigurations"
    """<p>The relational filger configurations included in the configuration details of the Amazon Redshift data source.</p>"""
    redshift_credential_configuration: NotRequired[
        "capo_datazone.types.redshift_credential_configuration.RedshiftCredentialConfiguration"
    ]
    redshift_storage: "capo_datazone.types.redshift_storage.RedshiftStorage"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RedshiftRunConfigurationOutput:
    out: RedshiftRunConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("dataAccessRole") is not None:
        out["data_access_role"] = data["dataAccessRole"]
    if data.get("relationalFilterConfigurations") is not None:
        import capo_datazone.types.relational_filter_configurations

        out["relational_filter_configurations"] = (
            capo_datazone.types.relational_filter_configurations._deserialize_json(
                data["relationalFilterConfigurations"]
            )
        )
    else:
        out["relational_filter_configurations"] = []
    if data.get("redshiftCredentialConfiguration") is not None:
        import capo_datazone.types.redshift_credential_configuration

        out["redshift_credential_configuration"] = (
            capo_datazone.types.redshift_credential_configuration._deserialize_json(
                data["redshiftCredentialConfiguration"]
            )
        )
    if data.get("redshiftStorage") is not None:
        import capo_datazone.types.redshift_storage

        out["redshift_storage"] = (
            capo_datazone.types.redshift_storage._deserialize_json(
                data["redshiftStorage"]
            )
        )
    else:
        out["redshift_storage"] = {"$unknown": {"name": ""}}
    return out
