"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedQueryOutputConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError, SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.intermediate_table_output_configuration
    import capo_cleanrooms.types.protected_query_distribute_output_configuration
    import capo_cleanrooms.types.protected_query_member_output_configuration
    import capo_cleanrooms.types.protected_query_s3_output_configuration


class ProtectedQueryOutputConfigurationS3Member(TypedDict, closed=True):
    s3: "capo_cleanrooms.types.protected_query_s3_output_configuration.ProtectedQueryS3OutputConfiguration"


class ProtectedQueryOutputConfigurationMemberMember(TypedDict, closed=True):
    member: "capo_cleanrooms.types.protected_query_member_output_configuration.ProtectedQueryMemberOutputConfiguration"


class ProtectedQueryOutputConfigurationDistributeMember(TypedDict, closed=True):
    distribute: "capo_cleanrooms.types.protected_query_distribute_output_configuration.ProtectedQueryDistributeOutputConfiguration"


class ProtectedQueryOutputConfigurationIntermediateTableMember(TypedDict, closed=True):
    intermediateTable: "capo_cleanrooms.types.intermediate_table_output_configuration.IntermediateTableOutputConfiguration"


ProtectedQueryOutputConfiguration: TypeAlias = (
    ProtectedQueryOutputConfigurationS3Member
    | ProtectedQueryOutputConfigurationMemberMember
    | ProtectedQueryOutputConfigurationDistributeMember
    | ProtectedQueryOutputConfigurationIntermediateTableMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ProtectedQueryOutputConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ProtectedQueryOutputConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3" in value:
        import capo_cleanrooms.types.protected_query_s3_output_configuration

        return {
            "s3": capo_cleanrooms.types.protected_query_s3_output_configuration._serialize_json(
                value["s3"]
            )
        }
    elif "member" in value:
        import capo_cleanrooms.types.protected_query_member_output_configuration

        return {
            "member": capo_cleanrooms.types.protected_query_member_output_configuration._serialize_json(
                value["member"]
            )
        }
    elif "distribute" in value:
        import capo_cleanrooms.types.protected_query_distribute_output_configuration

        return {
            "distribute": capo_cleanrooms.types.protected_query_distribute_output_configuration._serialize_json(
                value["distribute"]
            )
        }
    elif "intermediateTable" in value:
        import capo_cleanrooms.types.intermediate_table_output_configuration

        return {
            "intermediateTable": capo_cleanrooms.types.intermediate_table_output_configuration._serialize_json(
                value["intermediateTable"]
            )
        }
    else:
        raise SerializationError(
            "ProtectedQueryOutputConfiguration: no variant present"
        )


def _deserialize_json(data: dict) -> ProtectedQueryOutputConfiguration:
    if data.get("s3") is not None:
        import capo_cleanrooms.types.protected_query_s3_output_configuration

        return {
            "s3": capo_cleanrooms.types.protected_query_s3_output_configuration._deserialize_json(
                data["s3"]
            )
        }
    elif data.get("member") is not None:
        import capo_cleanrooms.types.protected_query_member_output_configuration

        return {
            "member": capo_cleanrooms.types.protected_query_member_output_configuration._deserialize_json(
                data["member"]
            )
        }
    elif data.get("distribute") is not None:
        import capo_cleanrooms.types.protected_query_distribute_output_configuration

        return {
            "distribute": capo_cleanrooms.types.protected_query_distribute_output_configuration._deserialize_json(
                data["distribute"]
            )
        }
    elif data.get("intermediateTable") is not None:
        import capo_cleanrooms.types.intermediate_table_output_configuration

        return {
            "intermediateTable": capo_cleanrooms.types.intermediate_table_output_configuration._deserialize_json(
                data["intermediateTable"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ProtectedQueryOutputConfiguration: no recognized variant key"
        )
