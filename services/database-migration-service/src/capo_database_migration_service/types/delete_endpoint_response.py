"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DeleteEndpointResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.endpoint


class DeleteEndpointResponse(TypedDict, closed=True):
    endpoint: NotRequired["capo_database_migration_service.types.endpoint.Endpoint"]
    """<p>The endpoint that was deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteEndpointResponse:
    out: DeleteEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("Endpoint") is not None:
        import capo_database_migration_service.types.endpoint

        out["endpoint"] = (
            capo_database_migration_service.types.endpoint._deserialize_aws_json_1_1(
                data["Endpoint"]
            )
        )
    return out


def _redact_sensitive(value: DeleteEndpointResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "endpoint" in value:
        import capo_database_migration_service.types.endpoint

        out["endpoint"] = (
            capo_database_migration_service.types.endpoint._redact_sensitive(
                value["endpoint"]
            )
        )
    return out
