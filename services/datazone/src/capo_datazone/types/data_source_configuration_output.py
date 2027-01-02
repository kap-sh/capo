"""Generated from Smithy shape ``com.amazonaws.datazone#DataSourceConfigurationOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.glue_run_configuration_output
    import capo_datazone.types.redshift_run_configuration_output
    import capo_datazone.types.sage_maker_run_configuration_output


class DataSourceConfigurationOutputGlueRunConfigurationMember(TypedDict, closed=True):
    glueRunConfiguration: (
        "capo_datazone.types.glue_run_configuration_output.GlueRunConfigurationOutput"
    )


class DataSourceConfigurationOutputRedshiftRunConfigurationMember(
    TypedDict, closed=True
):
    redshiftRunConfiguration: "capo_datazone.types.redshift_run_configuration_output.RedshiftRunConfigurationOutput"


class DataSourceConfigurationOutputSageMakerRunConfigurationMember(
    TypedDict, closed=True
):
    sageMakerRunConfiguration: "capo_datazone.types.sage_maker_run_configuration_output.SageMakerRunConfigurationOutput"


DataSourceConfigurationOutput: TypeAlias = (
    DataSourceConfigurationOutputGlueRunConfigurationMember
    | DataSourceConfigurationOutputRedshiftRunConfigurationMember
    | DataSourceConfigurationOutputSageMakerRunConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSourceConfigurationOutput:
    if data.get("glueRunConfiguration") is not None:
        import capo_datazone.types.glue_run_configuration_output

        return {
            "glueRunConfiguration": capo_datazone.types.glue_run_configuration_output._deserialize_json(
                data["glueRunConfiguration"]
            )
        }
    elif data.get("redshiftRunConfiguration") is not None:
        import capo_datazone.types.redshift_run_configuration_output

        return {
            "redshiftRunConfiguration": capo_datazone.types.redshift_run_configuration_output._deserialize_json(
                data["redshiftRunConfiguration"]
            )
        }
    elif data.get("sageMakerRunConfiguration") is not None:
        import capo_datazone.types.sage_maker_run_configuration_output

        return {
            "sageMakerRunConfiguration": capo_datazone.types.sage_maker_run_configuration_output._deserialize_json(
                data["sageMakerRunConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "DataSourceConfigurationOutput: no recognized variant key"
        )
